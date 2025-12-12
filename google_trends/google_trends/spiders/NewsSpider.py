from pathlib import Path
import re
from datetime import datetime, timezone
import time

import scrapy

from scrapy_splash import SplashRequest 


class NewsSpider(scrapy.Spider):
    name = "news"
    #query =""
    urlsPointer = 0
    taskInQueue = 0

    def __init__(self, querys, *args, **kwargs):
        super(NewsSpider, self).__init__(*args, **kwargs)
        self.querys = list(map(lambda x: x.replace(" ", "+"), querys)) 
   
    def start_requests(self):
        print("step")
        self.urls = list(map(lambda x: f"https://duckduckgo.com/?q={x}+wiadomosci&t=lm&df=d&ia=web", self.querys))
        
        
        
        yield SplashRequest(url=self.urls[self.urlsPointer], callback=self.parse, args={'wait': 3}, cb_kwargs={"fileName": self.querys[self.urlsPointer]})
        self.urlsPointer+=1
            #yield scrapy.Request(url=url, callback=self.parse)

    

    def parse(self, response, fileName):
        print("jestem bohaterem")
        
        pageNumber = 4
        self.taskInQueue = pageNumber
        for row in response.xpath('//ol[@class="react-results--main"]//li[@class="wLL07_0Xnd1QZpzpfR4W"]'):
            if pageNumber >0:
                nextUrl = row.xpath('.//a[contains(@class, "eVNpHGjtxRBq_gLOfGDr") and contains(@class, "LQNqh2U1kzYxREs65IJu")]/@href').get()
                pageNumber -=1
                print(nextUrl)
                print(pageNumber)
                yield SplashRequest(url=nextUrl, callback=self.praseNewsWebpage, args={'wait': 3}, cb_kwargs={"fileName": fileName})
        

            
    def praseNewsWebpage(self, response, fileName):

        aviableCharNumber = 5000
        #print(response.xpath('//body').get())
        print('idk')
        con = {}

        paragraphs = response.xpath("//p")
        for paragraph in paragraphs:
            rr = paragraph.xpath("./ancestor::div[1]").get()

            paragraphLenght = 0
            if paragraph.xpath("./text()").get() is not None:
                paragraphLenght = len(paragraph.xpath("./text()").get())

            if (rr is not None) and (rr not in con):
                
                con[rr] = paragraphLenght
            elif rr is not None:
                con[rr] += paragraphLenght
        
        print("pierwszy etap")
       
        for paragraph in paragraphs:

            paragraphLenght = 0
            if paragraph.xpath("./text()").get() is not None:
                paragraphLenght = len(paragraph.xpath("./text()").get())
                paragraphText = paragraph.xpath("./text()").get()
            
                    #print(paragrafLenght)
                    #print(paragraf)
            rr = paragraph.xpath("./ancestor::div[1]").get()

            if rr is not None and con[rr] > 150 and paragraphLenght > 40:
                if aviableCharNumber>=paragraphLenght:
                    yield {
                        "paragraph": paragraphText,
                        "fileName": fileName.replace("+", " ")
                    }

                    aviableCharNumber -= paragraphLenght
                   

                elif aviableCharNumber>0:
                    yield {
                        "paragraph": paragraphText[0:aviableCharNumber],
                        "fileName": fileName.replace("+", " ")
                    }

                    aviableCharNumber= 0

        print("drugi etap")

        self.taskInQueue-=1
        print("hellooo")
        print(self.taskInQueue)
        print(self.urlsPointer)
        print(len(self.urls))
        if (self.urlsPointer<len(self.urls)) and (self.taskInQueue==0):
            print(self.querys[self.urlsPointer])
            yield SplashRequest(url=self.urls[self.urlsPointer], callback=self.parse, args={'wait': 3}, cb_kwargs={"fileName": self.querys[self.urlsPointer]})
            self.urlsPointer+=1
            

         