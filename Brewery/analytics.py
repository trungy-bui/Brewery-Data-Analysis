from db import engine, get_cursor

cursor = get_cursor()
cursor.execute("""
    CREATE OR REPLACE VIEW summary_view AS 
    SELECT 
        COUNT(*) AS total_companies,
        COUNT(DISTINCT brewery_type) AS total_breweries_type,
        COUNT (DISTINCT CITY) AS total_cities
    FROM clean_brewery_data
""", engine)
cursor.execute("""
    CREATE OR REPLACE VIEW top_city_by_breweries AS
    SELECT
        city,
        COUNT(*) AS brewery_count
    FROM clean_brewery_data
    GROUP BY city
    ORDER BY brewery_count DESC
    LIMIT 1; 
""", engine)
cursor.connection.commit()