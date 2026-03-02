import mysql.connector

BATCH_SIZE = 2000 # number of rows to insert at a time


def connection(): # function to connect to the database
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz"
    )


def create_tables(cursor): # function to create the tables
    cursor.execute("CREATE DATABASE IF NOT EXISTS grabfood_db")
    cursor.execute("USE grabfood_db") # use the database
 
 # create the tables restaurant and menu_item 
    
    # restaurant table primary key id , unique is id 
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS restaurant (
        id VARCHAR(30) Unique PRIMARY KEY, 
        name VARCHAR(255),
        address VARCHAR(255),
        restaurant_logo TEXT,
        timeZone VARCHAR(100),
        estimated_delivery_time INT,
        distanceInKm FLOAT,
        tips TEXT,
        rating FLOAT,
        voteCount INT,
        deliverBy VARCHAR(50),
        radius INT,
        open_status BOOLEAN,
        displayedHours VARCHAR(50),
        sun VARCHAR(50),
        mon VARCHAR(50),
        tue VARCHAR(50),
        wed VARCHAR(50),
        thu VARCHAR(50),
        fri VARCHAR(50),
        sat VARCHAR(50)
    )
    """)

    # menu_item table  primary key item_id and category_name , unique is item_id , 
    # foreign key is restaurant_id references the id in the restaurant table 

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS menu_item (
        item_id VARCHAR(50),
        restaurant_id VARCHAR(30),
        category_name VARCHAR(100),
        name VARCHAR(255),
        available BOOLEAN,
        price_rm FLOAT,
        imgHref TEXT,
        description TEXT,
        PRIMARY KEY (item_id, category_name),
        unique (item_id),
        FOREIGN KEY (restaurant_id) REFERENCES restaurant(id)
    )
    """)

# insert the data into the database
def insert_batch(restaurants):
    conn = connection()
    cursor = conn.cursor()

    create_tables(cursor)

    restaurant_query = """
    INSERT IGNORE INTO restaurant VALUES
    (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    menu_query = """
    INSERT IGNORE INTO menu_item VALUES
    (%s,%s,%s,%s,%s,%s,%s,%s)
    """

    restaurant_batch = []
    menu_batch = []

    for restaurant in restaurants:
        timing = restaurant.timing or {}

        restaurant_batch.append((
            restaurant.id,
            restaurant.name,
            restaurant.cuisine,
            restaurant.restaurant_logo,
            restaurant.timeZone,
            restaurant.estimated_delivery_time,
            restaurant.distanceInKm,
            restaurant.tips,
            restaurant.rating,
            restaurant.voteCount,
            restaurant.deliverBy,
            restaurant.radius,
            timing.get("open"),
            timing.get("displayedHours"),
            timing.get("sun"),
            timing.get("mon"),
            timing.get("tue"),
            timing.get("wed"),
            timing.get("thu"),
            timing.get("fri"),
            timing.get("sat")
        ))

        for item in restaurant.menu:
            menu_batch.append((
                item.item_id,
                restaurant.id,
                item.category_name,
                item.name,
                item.available,
                item.price_rm,
                item.imgHref,
                item.description
            ))
            # batches of 2000 rows

    for i in range(0, len(restaurant_batch), BATCH_SIZE):
        cursor.executemany(restaurant_query, restaurant_batch[i:i+BATCH_SIZE])

    for i in range(0, len(menu_batch), BATCH_SIZE):
        cursor.executemany(menu_query, menu_batch[i:i+BATCH_SIZE])

    conn.commit()
    cursor.close()
    conn.close()    