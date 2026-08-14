# -*- coding: utf-8 -*-
"""
Created on Fri Aug  7 15:20:42 2026

@author: user
"""

import json,requests

url = "https://data.moenv.gov.tw/api/v2/aqx_p_02?api_key=b7df779e-71a6-4148-8379-5afbd441d803&limit=1000&sort=datacreationdate%20desc&format=JSON"

result = requests.get(url, verify=False)
# result.json() 也可以
data=json.loads(result.text)
for item in data[:10]:
    print(item['county'],item['site'],item['pm25'],item['datacreationdate'])

