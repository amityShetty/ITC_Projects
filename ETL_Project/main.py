import csv
import logging
import shutil
from pathlib import Path
from datetime import datetime,date

BASE = Path(__file__).parent
BRONZE=BASE/"Bronze"
SILVER=BASE/"Silver"
quarantine_folder = Path(BASE/"quarantine")
silver_folder = Path(BASE/"Silver")
rejected_folder = Path(BASE/"Rejected")
gold_folder = Path(BASE/"Gold")

expected_sales_fields=['transaction_id','customer_id','product_id','quantity','discount_pct','payment_method','sale_date','store']

logging.basicConfig(filename=f"{BASE}/ETL.log",level=logging.INFO,format='%(asctime)s | %(levelname)s | %(message)s')

logging.info("ETL has started.")

def extract_data():
    file_name=f"sales_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv"
    try:
        logging.info("Extracting data from BRONZE files: customers, products and sales.")

        with open(f"{BRONZE}/customers.csv","r") as file:
            customer_details=list(csv.DictReader(file))

        with open(f"{BRONZE}/products.csv","r") as file:
            product_details=list(csv.DictReader(file))

        with open(f"{BRONZE}/sales.csv","r") as file:
            reader=csv.DictReader(file)
            sales_fields=reader.fieldnames
            sales_details=list(reader)

        if sales_fields==expected_sales_fields:
            logging.info("All the expected fields exist and are in order in the sales.csv file.")
        else:
            missing_fields = set(expected_sales_fields) - set(sales_fields or [])
            extra_fields = set(sales_fields or []) - set(expected_sales_fields)

            logging.error(f"Schema validation failed. Missing fields: {missing_fields}, Unexpected fields: {extra_fields}, the file has been quarantined")
        
            quarantine_folder.mkdir(parents=True, exist_ok=True)
            shutil.move(f"{BASE}/Bronze/sales.csv",f"{BASE}/quarantine/{file_name}")
            return 1
        
        if not sales_details:
            logging.info("sales.csv file has no data. The file has been quarantined.")
            quarantine_folder.mkdir(parents=True, exist_ok=True)
            shutil.move(f"{BASE}/Bronze/sales.csv",f"{BASE}/quarantine/{file_name}")
            return 1

        return file_name,customer_details,product_details,sales_details

    except OSError as e:
        logging.exception(f"Data extraction failed due to {e}")
        return 1
 
def get_processed_transaction_ids():

    processed_ids = set()

    if not silver_folder.exists():
        return processed_ids

    for csv_file in silver_folder.glob("sales_*.csv"):

        with open(csv_file, "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:
                processed_ids.add(row["transaction_id"])

    return processed_ids

def transform(file_name,customer_details,product_details,sales_details):

    invalid_records=[]
    valid_records=[]
    tran_ids=set()
    de_dup_sales_details=[]

    processed_ids=get_processed_transaction_ids()

    logging.info("Cleaning and transformation has begun")
    
    customer_id={cust["customer_id"]for cust in customer_details}
    product_id={prod["product_id"] for prod in product_details}

    for sale in sales_details:
        for key in sale:
            sale[key] = sale[key].strip()

        
        if sale["transaction_id"] not in tran_ids and sale["transaction_id"] not in processed_ids:
            tran_ids.add(sale["transaction_id"])
            de_dup_sales_details.append(sale)
    
    no_of_dups=len(sales_details)-len(de_dup_sales_details)

    for sale in de_dup_sales_details:

        sale["payment_method"]=sale["payment_method"].title()

        try:
            sale["quantity"]=int(sale["quantity"])
            sale["discount_pct"]=int(sale["discount_pct"] or 0)
            sale["sale_date"] = datetime.strptime(sale["sale_date"], "%Y-%m-%d").strftime("%Y-%m-%d")
        except Exception as e:
            logging.warning(f"Type conversion failed for {sale} record due to {e}")
            invalid_records.append(sale)
            continue
    
        if sale["customer_id"] not in customer_id or sale["product_id"] not in product_id or sale["quantity"]<0 or sale["discount_pct"]<0:
            logging.warning(f"Invalid record found {sale}")
            invalid_records.append(sale)
            continue
        
        valid_records.append(sale)

    logging.info(f"Total input records: {len(sales_details)}")
    logging.info(f"Duplicate records: {no_of_dups}")
    logging.info(f"Valid records: {len(valid_records)}")
    logging.info(f"Invalid records: {len(invalid_records)}")

    if len(sales_details) == (len(valid_records) + len(invalid_records) + no_of_dups):
        logging.info("Record count reconciliation successful")
    else:
        logging.error("Record count reconciliation failed")
        return 1

    if len(invalid_records)>0:
        try:
            rejected_folder.mkdir(parents=True,exist_ok=True)

            with open(rejected_folder/file_name,"w",newline="") as file:
                writer=csv.DictWriter(file,fieldnames=expected_sales_fields)
                writer.writeheader()
                writer.writerows(invalid_records)
            
            logging.info("Rejected records are now in Rejected folder")

        except Exception as e:
            logging.exception(f"Unable to write to invaid records to invalid_file, due to {e}")
            return 1
    else:
        logging.info("No invalid records found, hence, new rejected file not created")

    if len(valid_records)>0:
        
        try:
            silver_folder.mkdir(parents=True, exist_ok=True)

            with open(silver_folder/file_name,"w",newline="") as file:
                writer=csv.DictWriter(file,fieldnames=expected_sales_fields)
                writer.writeheader()
                writer.writerows(valid_records)

            logging.info("Cleaned records are now in Silver layer")

            return silver_folder/file_name

        except Exception as e:
            logging.exception(f"Unable to write to Silver layer, due to {e}")
            return 1
    else:
        logging.info("No valid records found, hence, new Silver file not created")
        return 1

def generate_sales_report(filename,customer_details,product_details):

    logging.info("Generating sales report")

    report_fields=['transaction_id','customer','product','category','unit_price','quantity','discount_pct','payment_method','sale_date','store','revenue','discount','VAT','total']

    customer_lookup = {cust["customer_id"]: cust["name"]for cust in customer_details}

    product_lookup={prod["product_id"]:prod["product_name"]for prod in product_details}

    report_rows=[]

    try:
        with open(filename,"r") as file:
            silver_records=list(csv.DictReader(file))

    except OSError as e:
        logging.exception(f"Cannot read Silver file due to {e}")
        return 1
    
    try:
        for sil in silver_records:
            
            report_row={}

            report_row["transaction_id"]=sil["transaction_id"]
            report_row["customer"]=customer_lookup.get(sil["customer_id"])

            for prod in product_details:
                if sil["product_id"]==prod["product_id"]:
                    report_row["product"]=prod["product_name"]
                    report_row["category"]=prod["category"]
                    report_row["unit_price"]=float(prod["price"])
            report_row["quantity"]=int(sil["quantity"])
            report_row["discount_pct"]=float(sil["discount_pct"])
            report_row["payment_method"]=sil["payment_method"]
            report_row["sale_date"]=sil["sale_date"]
            report_row["store"]=sil["store"]
            report_row["revenue"]=report_row["unit_price"]*report_row["quantity"]
            report_row["discount"]=round(report_row["revenue"]*(report_row["discount_pct"]/100),2)
            report_row["VAT"]=round(report_row["revenue"] * (0.20), 2)
            report_row["total"]=round(report_row["revenue"]-report_row["discount"]+report_row["VAT"],2)
        
            report_rows.append(report_row)

        logging.info("Complete Sales Report generated")

    except Exception as e:
        logging.exception(f"Report could not be generated due to {e}")

    try:

        gold_folder.mkdir(parents=True,exist_ok=True)  
        filename=f"complete_report_{filename.name}"

        with open(gold_folder/filename,"w") as file:
            writer=csv.DictWriter(file,fieldnames=report_fields)
            writer.writeheader()
            writer.writerows(report_rows)
        
        logging.info("You may now find Sales Report generated in Gold layer")

        return gold_folder/filename

    except Exception as e:
        logging.exception(f"Report file was not generated due to {e}")


def generate_store_wise_report(sales_report_file,customer_details,product_details):
    
    logging.info("Generating store wise report")

    stores=set()
    stores_report={}
    
    report_fields=['store_name','total_transactions','total_quantity','total_revenue']

    try:
        with open(sales_report_file,"r") as file:
            report_records=list(csv.DictReader(file))

    except OSError as e:
        logging.exception(f"Cannot read Sales report file due to {e}")
        return 1

    try:
        for rec in report_records:
            if rec["store"] not in stores:
                stores.add(rec["store"])
                stores_report[rec["store"]]={
                    'store_name':rec["store"],
                    'total_transactions':int(1),
                    'total_quantity':int(rec['quantity']),
                    'total_revenue':float(rec['total'])
                }
            else:
                stores_report[rec["store"]]['total_transactions']+=int(1)
                stores_report[rec["store"]]['total_quantity']+=int(rec['quantity'])
                stores_report[rec["store"]]['total_revenue']+=float(rec['total'])

        logging.info("Store wise report generated")

    except Exception as e:
        logging.exception(f"Could not generate store wise report due to {e}")
    
    try:
        with open(sales_report_file.parent/"stores_sales_report_file.csv","w") as file:
            writer=csv.DictWriter(file,fieldnames=report_fields)
            writer.writeheader()
            writer.writerows(stores_report.values())
        
        logging.info("Store wise report can be now found in Gold layer")

    except Exception as e:
        logging.exception(f"Store wise report was not uploaded to Gold layer due to {e}")

def generate_category_wise_report(sales_report_file,customer_details,product_details):
    
    logging.info("Generating category wise report")
    
    report_fields=['category','total_revenue']

    category=set()
    category_report={}
    
    try:
        with open(sales_report_file,"r") as file:
            report_records=list(csv.DictReader(file))

    except OSError as e:
        logging.exception(f"Cannot read reports file due to {e}")
        return 1

    try:
    
        for rec in report_records:
            if rec["category"] not in category:
                category.add(rec["category"])
                category_report[rec["category"]]={
                    'category':rec["category"],
                    'total_revenue':float(rec['total'])
                }
            else:
                category_report[rec["category"]]['total_revenue']+=float(rec['total'])
        
        logging.info("Category wise report generated")

    except Exception as e:
        logging.exception(f"Could not generate category wise report due to {e}")
    
    try:

        with open(sales_report_file.parent/"category_sales_report_file.csv","w") as file:
            writer=csv.DictWriter(file,fieldnames=report_fields)
            writer.writeheader()
            writer.writerows(category_report.values())

    except Exception as e:
        logging.exception(f"Category wise report was not uploaded to Gold layer due to {e}")


if __name__=="__main__":
    res=extract_data()
    if res==1:
        logging.info("ELT pipeline terminates here")
    else:
        file_name,customer_details,product_details,sales_details=res
        silver_file_name=transform(file_name,customer_details,product_details,sales_details)

        if silver_file_name==1:
            logging.info("ETL terminates here")
        else:
            sales_report_file=generate_sales_report(silver_file_name,customer_details,product_details)

            generate_store_wise_report(sales_report_file,customer_details,product_details)

            generate_category_wise_report(sales_report_file,customer_details,product_details)

