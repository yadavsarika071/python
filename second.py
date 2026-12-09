stock_prices = { 'company' :'editor' , 'price' : 297}
# add key and its value to the dictionary
stock_prices[ 'price' ] =723
# add key and its value to the dictionary
stock_prices [ 'put values' ] = 'buy'
# print the dictonary variable
print(stock_prices)

data = {
    "company": "editor",
    "price": 723,
    "put values": "buy"
}
#value access
print(data["company"])
# value add
data["location"] = "Jaipur"
print(data)
# price change update
data["price"] = 1000
print(data)
# data keys show
print(data.keys())
# delete values
data.pop("put values")
print(data)
# data values show
print(data.values())
# show data items
print(data.items())



# consider a dictionary value and convert them into list
data = {
    "company": "sarika",
    "price": 345
}
values_list = list(data.values())
print(values_list)

# get all value dictionary value convert into tuple form 
values_tuple = tuple(data.values())
print(values_tuple)

data = {
    "company": "editor",
    "price": 723,
    "put values": "buy"
}

print("Original Dictionary:", data)

data["price"] = 1000
print("Updated Dictionary:", data)

data["location"] = "Jaipur"
print("Added Dictionary:", data)

print("All Keys:", data.keys())
print("All Values:", data.values())

data.pop("put values")
print("After Delete:", data)

print("Total Items:", len(data))



sentence = "A futures contract is a derivative but the futures exchange doesn't call them derivatives they call them futures"

words = sentence.split()

result = {}

for word in words:
    if word in result:
        result[word] += 1
    else:
        result[word] = 1

print(result)
