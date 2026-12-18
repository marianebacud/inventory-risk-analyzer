
import csv

def analyze_inventory():
    try:
        with open("inventory_data.csv", "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            print("PRODUCTS THAT NEED REORDERING")
            print("--------------------------------")

            found_products = False

            for row in reader:
                product_id = row["product_id"]
                category = row["category"]

                try:
                    stock_text = row["stock_level"].strip()

                    # Treat "Out of Stock" as zero.
                    if stock_text.lower() == "out of stock":
                        stock_level = 0
                    else:
                        stock_level = float(stock_text)

                    reorder_threshold = float(row["reorder_threshold"])

                    if stock_level < reorder_threshold:
                        print(f"Product ID: {product_id} | Category: {category}")
                        found_products = True

                except (ValueError, AttributeError):
                    print(f"Warning: Invalid stock data for {product_id}. Skipping.")

            if not found_products:
                print("No products currently need reordering.")

    except FileNotFoundError:
        print("Error: inventory_data.csv was not found.")


if __name__ == "__main__":
    analyze_inventory()
