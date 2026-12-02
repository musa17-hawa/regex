Some regex examples:

Json Key Parser:
	r".*"(\w+)"\s*?:/gm"
	or
	</(m?).*"(\w+)"\s*?:/>

example:


<code>
import re

text = '''{
  "meta": {
    "totalPages": 13
  },
  "data": [
    {
      "type": "articles",
      "id": "3",
      "attributes": {
        "title": "JSON:API paints my bikeshed!",
        "body": "The shortest article. Ever.",
        "created": "2015-05-22T14:56:29.000Z",
        "updated": "2015-05-22T14:56:28.000Z"
      }
    }
  ],
  "links": {
    "self": "http://example.com/articles?page[number]=3&page[size]=1",
    "first": "http://example.com/articles?page[number]=1&page[size]=1",
    "prev": "http://example.com/articles?page[number]=2&page[size]=1",
    "next": "http://example.com/articles?page[number]=4&page[size]=1",
    "last": "http://example.com/articles?page[number]=13&page[size]=1"
  }
}'''
pattern = r'(?m)\.*"(\w+)"\s*?:'  # Matches all json keys

# Find first match
match = re.search(pattern, text)
if match:
    print(f"First match: {match.group()}\n\n_______________")  # Output
else:
    print("No matches found !!\n\n\n")
# Find all matches
keys = re.findall(pattern, text)
for key in keys:
    print(key)
print(f"_______________\n\nkeys:\n\n {keys}")  # Output

</code>