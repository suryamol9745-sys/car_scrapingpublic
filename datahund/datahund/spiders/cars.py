# import scrapy


# class cars(scrapy.Spider):
#     name = 'car'
#     start_urls = ['https://classiccars.com/listings/find/until-1990']

#     def parse(self , response):
#         for products in response.css('div.search-result-item.w100.featured'):
#             try:
#                  yield{
#                     'name':products.css('div.dark.mrg-b-sm.b.fs-20.w100.height-rw.h-sri-car-title::text').get(),
#                     'price':products.css('.mrg-b-sri-price span::text').get().replace('$',''),
#                     'link':products.css('a.d-block.w100.dark-link').attrib['href'],
#                      }
#             except:
#                 yield{
#                     'name':products.css('div.dark.mrg-b-sm.b.fs-20.w100.height-rw.h-sri-car-title::text').get(),
#                     'price': 'Best Offer',
#                     'link':products.css('a.d-block.w100.dark-link').attrib['href'],
#                      }

#         next_page = response.css('span.fs-12').attr['href']
#         if next_page is not None:
#             yield response.follow(next_page, callback=self.parse)



import scrapy

class CarsSpider(scrapy.Spider):
    name = "cars"
    start_urls = ["https://classiccars.com/listings/find/until-1990"]

    def parse(self, response):

        # get car links
        for car in response.css("div.search-result-item"):
            link = car.css("a.d-block.w100.dark-link::attr(href)").get()

            if link:
                yield response.follow(link, callback=self.parse_car)

        # next page
        # next_page = response.css('a[title="Go to page"]::attr(href)').get()

        # if next_page:
        #     yield response.follow(next_page, callback=self.parse)
        for next_page in response.css('ul.pagination a::attr(href)').getall():
            yield response.follow(next_page, callback=self.parse)


    def parse_car(self, response):

        item = {}

        item['product_url'] = response.url
        item['product_name'] = response.css("h1::text").get()
        item['description'] = " ".join(response.css("div.description *::text").getall())

        item['listing_id'] = response.css("span:contains('CC-')::text").get()
        item['price'] = response.css("span.price::text").get()
        item['location'] = response.css("span[itemprop='addressLocality']::text").get()

        item['year'] = response.css("div.vehicle-details span:contains('Year') + span::text").get()
        item['make'] = response.css("div.vehicle-details span:contains('Make') + span::text").get()
        item['model'] = response.css("div.vehicle-details span:contains('Model') + span::text").get()

        item['exterior_color'] = response.css("span:contains('Exterior Color') + span::text").get()
        item['interior_color'] = response.css("span:contains('Interior Color') + span::text").get()

        item['transmission'] = response.css("span:contains('Transmission') + span::text").get()
        item['odometer'] = response.css("span:contains('Mileage') + span::text").get()

        item['exterior_condition'] = response.css("span:contains('Exterior Condition') + span::text").get()
        item['seat_material'] = response.css("span:contains('Seat Material') + span::text").get()

        item['air_conditioning'] = response.css("span:contains('Air Conditioning') + span::text").get()
        item['engine_condition'] = response.css("span:contains('Engine Condition') + span::text").get()

        item['image_urls'] = response.css("img::attr(src)").getall()

        yield item