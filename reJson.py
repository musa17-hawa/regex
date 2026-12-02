import re

text = '''
{
    "_id": "6a01cc7efb88e60130cf469e",
    "index": 0,
    "guid": "96083b8b-421a-4315-be30-b38876e75e8c",
    "isActive": true,
    "balance": "$1,321.35",
    "picture": "http://placehold.it/32x32",
    "age": 34,
    "eyeColor": "brown",
    "name": "Shannon Roth",
    "gender": "female",
    "company": "ISOTRACK",
    "email": "shannonroth@isotrack.com",
    "phone": "+1 (891) 522-3853",
    "address": "978 Provost Street, Cutter, Wisconsin, 6907",
    "about": "Minim aliquip duis consequat officia esse. Eu elit ex laborum consequat quis in aliqua. Duis aliquip aliqua elit ut culpa aliqua minim exercitation consequat deserunt et ad deserunt tempor. Occaecat tempor eiusmod nisi reprehenderit quis ipsum sit ad occaecat cupidatat. Sit tempor eu non mollit aliquip occaecat eiusmod. Ipsum anim aute mollit cillum reprehenderit amet. Voluptate non commodo veniam commodo non sit ut irure incididunt aliquip pariatur ipsum laborum.\r\n",
    "registered": "2015-05-26T07:58:08 -03:00",
    "latitude": 55.897862,
    "longitude": 127.054239,
    "tags": [
      "eiusmod",
      "pariatur",
      "non",
      "duis",
      "ut",
      "exercitation",
      "consequat"
    ],
    "friends": [
      {
        "id": 0,
        "name": "Alexandra Michael"
      },
      {
        "id": 1,
        "name": "Powers Farrell"
      },
      {
        "id": 2,
        "name": "Slater Gibbs"
      }
    ],
    "greeting": "Hello, Shannon Roth! You have 6 unread messages.",
    "favoriteFruit": "apple"
  },
  {
    "_id": "6a01cc7e07d08864d0c56544",
    "index": 1,
    "guid": "014d12d9-63b3-4b27-a229-6ef2ab50b8d3",
    "isActive": true,
    "balance": "$2,664.11",
    "picture": "http://placehold.it/32x32",
    "age": 29,
    "eyeColor": "brown",
    "name": "Sybil Silva",
    "gender": "female",
    "company": "ZOLAVO",
    "email": "sybilsilva@zolavo.com",
    "phone": "+1 (870) 437-2122",
    "address": "556 Elton Street, Toftrees, Northern Mariana Islands, 2477",
    "about": "Magna irure id quis laborum ullamco aute in pariatur. Officia cillum eu consequat do tempor aliqua irure incididunt ut consectetur proident proident voluptate. Officia et voluptate eiusmod non excepteur proident est cillum ut enim exercitation aliquip nisi laboris. Cupidatat velit ad quis reprehenderit amet occaecat voluptate. Mollit enim mollit velit deserunt eu sint minim reprehenderit mollit cupidatat et incididunt laborum.\r\n",
    "registered": "2023-07-12T06:13:43 -03:00",
    "latitude": -39.860494,
    "longitude": 22.322073,
    "tags": [
      "commodo",
      "sunt",
      "minim",
      "exercitation",
      "laboris",
      "irure",
      "do"
    ],
    "friends": [
      {
        "id": 0,
        "name": "Nikki Anthony"
      },
      {
        "id": 1,
        "name": "Williamson Humphrey"
      },
      {
        "id": 2,
        "name": "Sara Meyer"
      }
    ],
    "greeting": "Hello, Sybil Silva! You have 1 unread messages.",
    "favoriteFruit": "strawberry"
  },
  {
    "_id": "6a01cc7eac24c5164e3bbc69",
    "index": 2,
    "guid": "68742622-195c-4fbb-9a48-88a48af90c35",
    "isActive": false,
    "balance": "$3,136.50",
    "picture": "http://placehold.it/32x32",
    "age": 37,
    "eyeColor": "blue",
    "name": "Bird Leon",
    "gender": "male",
    "company": "EYERIS",
    "email": "birdleon@eyeris.com",
    "phone": "+1 (842) 499-2348",
    "address": "543 Quincy Street, Cedarville, Texas, 9890",
    "about": "Et officia nostrud culpa ea eu qui cupidatat commodo pariatur exercitation sit. Adipisicing irure velit qui id minim non. Nisi laboris non cupidatat et adipisicing dolor elit cillum. Ea nostrud excepteur consequat ad adipisicing cupidatat anim ex voluptate non est eiusmod voluptate in.\r\n",
    "registered": "2016-11-23T03:53:57 -02:00",
    "latitude": -33.574883,
    "longitude": -122.419667,
    "tags": [
      "officia",
      "pariatur",
      "excepteur",
      "elit",
      "dolor",
      "enim",
      "et"
    ],
    "friends": [
      {
        "id": 0,
        "name": "Valdez Delaney"
      },
      {
        "id": 1,
        "name": "Sabrina Keller"
      },
      {
        "id": 2,
        "name": "Underwood Noel"
      }
    ],
    "greeting": "Hello, Bird Leon! You have 2 unread messages.",
    "favoriteFruit": "banana"
  },
  {
    "_id": "6a01cc7ea522548481a9e8ae",
    "index": 3,
    "guid": "6c35f887-4601-4ae4-bfb6-25602a68ed95",
    "isActive": true,
    "balance": "$1,905.37",
    "picture": "http://placehold.it/32x32",
    "age": 29,
    "eyeColor": "brown",
    "name": "Roman Henderson",
    "gender": "male",
    "company": "ZIALACTIC",
    "email": "romanhenderson@zialactic.com",
    "phone": "+1 (870) 465-3211",
    "address": "330 Senator Street, Calvary, Mississippi, 5629",
    "about": "Consectetur sunt id labore proident aute officia Lorem laborum eu sint. Est ipsum sint officia eiusmod irure excepteur commodo laboris duis adipisicing in cupidatat enim amet. Voluptate duis minim sunt commodo aliqua deserunt ea sunt esse duis excepteur. Proident occaecat officia dolor eiusmod deserunt aliquip reprehenderit eu esse magna ipsum ut eu. Amet velit culpa tempor Lorem et tempor nisi non voluptate. Aute id veniam est occaecat ut veniam velit aliquip elit ipsum ea ipsum sint consectetur.\r\n",
    "registered": "2025-12-04T03:18:17 -02:00",
    "latitude": -31.270494,
    "longitude": 45.542617,
    "tags": [
      "consectetur",
      "labore",
      "do",
      "dolore",
      "enim",
      "minim",
      "laboris"
    ],
    "friends": [
      {
        "id": 0,
        "name": "Bowman Giles"
      },
      {
        "id": 1,
        "name": "Whitfield Greene"
      },
      {
        "id": 2,
        "name": "Russo Lamb"
      }
    ],
    "greeting": "Hello, Roman Henderson! You have 6 unread messages.",
    "favoriteFruit": "banana"
  },
  {
    "_id": "6a01cc7e37e20310646ef4a2",
    "index": 4,
    "guid": "2e7e2577-908e-4626-b249-5e1d23049cae",
    "isActive": false,
    "balance": "$2,174.62",
    "picture": "http://placehold.it/32x32",
    "age": 37,
    "eyeColor": "green",
    "name": "Jasmine Leach",
    "gender": "female",
    "company": "GEEKOL",
    "email": "jasmineleach@geekol.com",
    "phone": "+1 (801) 512-2484",
    "address": "972 Poly Place, Hiseville, Ohio, 5892",
    "about": "Proident cillum Lorem labore dolor consequat mollit veniam occaecat excepteur. Minim ullamco aliqua eu ad qui pariatur ex enim mollit culpa dolor dolor sunt. Aliqua duis minim tempor laborum. Tempor dolor consectetur excepteur nostrud minim ad voluptate cillum.\r\n",
    "registered": "2020-05-21T09:10:53 -03:00",
    "latitude": -64.30055,
    "longitude": -106.415817,
    "tags": [
      "est",
      "anim",
      "irure",
      "officia",
      "incididunt",
      "aliqua",
      "proident"
    ],
    "friends": [
      {
        "id": 0,
        "name": "Annabelle Mcdowell"
      },
      {
        "id": 1,
        "name": "Navarro Stewart"
      },
      {
        "id": 2,
        "name": "Klein Baker"
      }
    ],
    "greeting": "Hello, Jasmine Leach! You have 8 unread messages.",
    "favoriteFruit": "strawberry"
  },
  {
    "_id": "6a01cc7ebef5f03b90ca42a9",
    "index": 5,
    "guid": "77d4d329-2d3b-4875-838c-af02b582915e",
    "isActive": true,
    "balance": "$3,495.12",
    "picture": "http://placehold.it/32x32",
    "age": 25,
    "eyeColor": "brown",
    "name": "Erika Adkins",
    "gender": "female",
    "company": "COMTRAIL",
    "email": "erikaadkins@comtrail.com",
    "phone": "+1 (870) 560-3382",
    "address": "608 Cranberry Street, Brewster, District Of Columbia, 412",
    "about": "Est aute in esse irure do dolor ex dolore non officia. Id veniam dolor eiusmod ut culpa. Ex Lorem voluptate do et reprehenderit excepteur Lorem eiusmod commodo ex fugiat. Sint non in eu est cupidatat cillum cillum dolor qui fugiat consectetur. Id qui veniam aliqua sunt. Aute nisi fugiat pariatur dolor deserunt et magna do deserunt sint labore incididunt laborum. Laboris ad nulla excepteur excepteur qui.\r\n",
    "registered": "2016-01-02T04:50:54 -02:00",
    "latitude": 42.43069,
    "longitude": -164.774816,
    "tags": [
      "laboris",
      "in",W
      "qui",
      "pariatur",
      "est",
      "do",
      "elit"
    ],
    "friends": [
      {
        "id": 0,
        "name": "Suzanne Mullins"
      },
      {
        "id": 1,
        "name": "Gould Lambert"
      },
      {
        "id": 2,
        "name": "Nolan Morin"
      }
    ],
    "greeting": "Hello, Erika Adkins! You have 1 unread messages.",
    "favoriteFruit": "banana"
  }
'''
# pattern = r'(?m)\.*"(\w+)"\s*?:'  # Matches all json keys.

# # Find first match
# match = re.search(pattern, text)
# if match:
#     print(f"Found match/matches: {match.group()}\n\n_______________")  # Output: 555-0199
# else:
#     print("No matches found !!\n\n\n")



# # Find all matches
# keys = re.findall(pattern, text)


# def keysCountDict(keys):
#   keysCountDict = {}
#   for key in keys:
#     keysCountDict[key] = keys.count(key)
#   return keysCountDict


# keysCountDict = keysCountDict(keys)
# tree="HEAD\n"
# print(keysCountDict)
# i = 0
# for key in keys:
#   if i == len(keys)-1:
#     break
#   if keysCountDict[keys[i]] == keysCountDict[keys[i+1]]:
#     tree+="\t"+key+"\n"
#   elif keysCountDict[keys[i]] < keysCountDict[keys[i+1]]:
#     tree+="\t\t"+key+"\n"
#     # tree+="\t"*int((keysCountDict[keys[i]]%(keysCountDict[keys[i-1]])))
#   else:
#     tree+="\t\t\t"+key+"\n"
#   i+=1
#     # keys.remove(key)
# print("Watch tree being build:\n\n\n\n", tree)


result = "HEAD\n"
for c in text:
  if c == "{":
    result+="\t"
  else:
    continue
    # findcolon = text.find(":")
    # print()
    # result+=text[:findcolon]
    # test = text[findcolon+1:]
    # result+="\n"
    # result+=text[text.find('"',1):text.find('"',2)]
print(result)