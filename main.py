from parser import read_data, parser
from db_config import insert_into_db,create_table

def main():
    file_path = "Burger King Locator _ Ahmedabad _ Fast Food Restaurant.html"
    table_name = "stores"
    data = read_data(file_path)
    abstract_data = parser(data)
    # write_data(abstract_data)
    create_table(table_name,abstract_data)
    insert_into_db(table_name,abstract_data)

if __name__ == "__main__":
    main()