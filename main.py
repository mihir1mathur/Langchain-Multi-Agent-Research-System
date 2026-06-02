from src.tools.tools import web_search, scrape_url
#output = scrape_url("https://www.sciencedaily.com/news/computers_math/artificial_intelligence/")
#print(output)
r =web_search.invoke("What is the latest reserach on using AI for climate change mitigation?")
print(r)