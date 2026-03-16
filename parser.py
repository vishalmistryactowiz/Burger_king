from lxml import html
import json

def read_data(file):
    with open(file, "r", encoding="utf-8") as f:
        tree = html.fromstring(f.read())
        return tree

def parser(data):
    store_list = []
    stores = data.xpath('//div[contains(@class,"store-info-box")]')
    for store in stores:
        name = store.xpath('string(.//li[@class="outlet-name"]//div[@class="info-text"])').strip()
        address = store.xpath('string(.//li[@class="outlet-address"]//div[@class="info-text"])').strip()
        phone = store.xpath('string(.//li[@class="outlet-phone"]//div[@class="info-text"])').strip()
        timing = store.xpath('string(.//li[@class="outlet-timings"]//div[@class="info-text"])').strip()

        store_dict = {
            "Name": name,
            "Address": address,
            "Phone": phone,
            "Timing": timing
        }
        store_list.append(store_dict)
    return store_list

def write_data(store_data):
    with open("BK.json", "w", encoding="utf-8") as f:
        json.dump(store_data, f, indent=4, ensure_ascii=False)