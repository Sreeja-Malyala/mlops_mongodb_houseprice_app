from config import collection

collection.insert_many([
    {
        "house_id": "H001",
        "area" : 1200,
        "bedrooms" : 3,
        "location" : "Urban",
        "price" : 150000
    },
    {
        "house_id": "H002",
        "area" : 800,
        "bedrooms" : 2,
        "location" : "Suburban",
        "price" : 95000
    },
    {
        "house_id": "H003",
        "area" : 1800,
        "bedrooms" : 4,
        "location" : "Urban",
        "price" : 170000
    }

])
print("Data Saved")