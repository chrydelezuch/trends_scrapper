from pathlib import Path
import re
from datetime import datetime, timezone
import time

import scrapy

from scrapy_splash import SplashRequest 


class TrendingNowSpider(scrapy.Spider):
    name = "trending_now"
    

    def __init__(self, runner, *args, **kwargs):
        super(TrendingNowSpider, self).__init__(*args, **kwargs)

        self.runner = runner

    def start_requests(self):
        urls = ["https://trends.google.com/trending?geo=PL&hl=en-US&hours=24&sort=search-volume&status=active"]
        for url in urls:
            yield SplashRequest(url=url, callback=self.parse, args={'wait': 3})


     #Trend start time calculation and conversion to ISO 8601
    def praseTime(self, time, currentTime):
        
        if None != re.search(r'\d+ hours ago', time):
            #return  datetime.fromtimestamp(currentTime-int(re.search(r'\d+', time).group())*3600 , tz=timezone.utc).isoformat(tzinfo=None, microsecond=0) 
            return currentTime-int(re.search(r'\d+', time).group())*3600
        elif None != re.search(r'\d+ minutes ago', time):
            #return datetime.fromtimestamp(currentTime-int(re.search(r'\d+', time).group())*60, tz=timezone.utc).isoformat(tzinfo=None, microsecond=0)
            return currentTime-int(re.search(r'\d+', time).group())*60
        else:
            #return datetime.fromtimestamp(currentTime-86400, tz=timezone.utc).isoformat() # If trends did not start a few hours or minutes ago, we assume they started 24 hours ago
            return currentTime-86400

    #convert 20K+ to 20000, 2M+ to 2000000...
    def praseSearchNumber(self, searchNumber):

        if None != re.search(r'\d+M\+', searchNumber):
            return int(re.search(r'\d', searchNumber).group())*1000000
        elif None != re.search(r'\d+K\+', searchNumber):
            return int(re.search(r'\d', searchNumber).group())*1000
        else:
            return int(re.search(r'\d', searchNumber).group())


    

    def parse(self, response):
        newsNumber = 5
        for row in response.xpath('//tbody[@jsname="cC57zf"]//tr'):
            if newsNumber>0:
                currentTime  = time.time()

                yield{
                'queryNames': row.xpath('.//td[contains(@class, "enOdEe-wZVHld-aOtOmf") and contains(@class, "jvkLtd")]//div[@class="mZ3RIc"]/text()').get(),
                'querySearchNumber': self.praseSearchNumber(row.xpath('.//td[contains(@class, "enOdEe-wZVHld-aOtOmf") and contains(@class, "dQOTjf")]//div[@class="lqv0Cb"]/text()').get()),
                'trendStartTime': self.praseTime(row.xpath('.//td[contains(@class, "enOdEe-wZVHld-aOtOmf") and contains(@class, "WirRge")]//div[@class="vdw3Ld"]/text()').get(), currentTime),
                #'time':  datetime.fromtimestamp(currentTime, tz=timezone.utc).isoformat() #convert time to ISO 8601
                'time':  currentTime
                }
            newsNumber -=1
         
    
   
      

