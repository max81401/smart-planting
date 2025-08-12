import requests
import json


def send(list1):
    url = 'https://script.google.com/macros/s/AKfycbwu045aAgfavPW6_Qx2-afmNgmAvbGygUpIsx4-mBkRFMvsFUA_tzn4tRTWyosdfTry/exec'

    params = {
        'name':'清洗前數據',
        'top':'true',
        'data':json.dumps(list1)
    }

    web = requests.get(url=url, params=params)
    print(web.status_code)
    print(web.text)



list1 = [1110,111,222,333]
send(list1)
