thislist={"car1":"volvo","car2":"bmw","car3":"wolkswagen"}
thislist["car4"]="volvo1"
thislist.update({"car5":"alto"})
# thislist.pop("car2")
# thislist.popitem()
# for x in thislist.values():
#     print(x)
# for x in thislist.values():
#     print(x)
for x,y in thislist.items():
    print(x,y)