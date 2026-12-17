# main.py
import ocr
import expiry_engine
import forecasting
db = database.Database()

# OCR to parse receipts
parsed_receipts = ocr.parse_receipts()

# Barcode hashing to identify products
product_hashes = ocr.get_product_hashes(parsed_receipts)

# Expiry Engine to manage expirations
expiry_engine.update_expirations(product_hashes, db)

# Forecasting to predict future needs
forecasting.predict_future_needs(db)