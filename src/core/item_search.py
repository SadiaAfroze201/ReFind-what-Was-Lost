"""
GenAI Acknowledgment (Assessment 1 - Assisted Reviewer):
In compliance with Keele University academic integrity policies, 
I took help from ChatGPT to understand how partial matching and
case insensitive searching work in Python. For example, I learned
how using lower() and strip() can help users search for items
without worrying about capital letters or extra spaces.
I also discussed my idea of searching for items using multiple
conditions and took suggestions from AI to improve the search logic.
During development, I used ChatGPT to review my written code,
find spelling mistakes, identify errors and understand why some
search results were not working as expected. I implemented the
search functions myself using what I learned and the suggestions
I received from AI.

Student Name: Sadia Afroze Zafrin
Student ID: 26032504
"""

#srching using id
def searchItemByID(items,item_ID):
    item_ID = str(item_ID).strip().lower()
    for item in items:
        if str(item.get("item_ID") or "").lower() == item_ID:
            return item
    return None

#srch item by name
def searchItemByName(items,item_name):
    found_items = []
    item_name = str(item_name).strip().lower()

    for item in items:
        name = str(item.get("item_name") or "").lower()
        if item_name and item_name in name:
            found_items.append(item)
    return found_items


# Srch item by category
def searchItemByCategory(items, category):
    found_items = []
    category=str(category).strip().lower()
    for item in items:
        item_category=str(item.get("category") or "").lower()
        if category and category in item_category:
            found_items.append(item)
    return found_items
               

#srch item by color
def searchItemByColor(items, color):
    found_items = []
    color = str(color).strip().lower()
    for item in items:
        item_color = str(item.get("color") or "").lower()
        if color and color in item_color:
            found_items.append(item)
    return found_items
               


#sarch item by brand
def searchItemByBrand(items,brand):
    found_items =[]
    brand = str(brand).strip().lower()
    for item in items:
        item_brand= str(item.get("brand") or "").lower()
        if brand and brand in item_brand:
            found_items.append(item)
    return found_items
               
 
#srch item by location
def searchItemByLocation(items,location):
    found_items=[]
    location=str(location).strip().lower()
    for item in items:
        item_location =str(item.get("location") or"").lower()
        if location and location in item_location:
            found_items.append(item)
    return found_items

#srch item by date
def searchItemByDate(items, date):
    found_items = []
    date = str(date).strip().lower()
    for item in items:
        item_date = str(item.get("date") or "").lower()
        if date and date in item_date:
            found_items.append(item)
    return found_items
               
 

#srch item by combining multiple things
def searchItems(items, category=None, color=None, brand=None,
                location=None, item_ID=None, item_name=None,
                date=None, item_type=None):
    found_items = []
    criteria = {
        "item_ID": item_ID,
        "item_name": item_name,
        "category": category,
        "color": color,
        "brand": brand,
        "location": location,
        "date": date,
        "item_type": item_type
    }

    for item in items:
        matches = True
        for field, keyword in criteria.items():
            if keyword is not None and str(keyword).strip():
                value = str(item.get(field) or "").lower()
                keyword = str(keyword).strip().lower()
                if keyword not in value:
                    matches = False
                    break
        if matches:
            found_items.append(item)
    return found_items