input = "Theee Wooorld Cuuup in Football"

output = "The World Cup in Fotbal"

result_string = ""
for index in range(len(input)):
    if len(result_string) == 0:
        result_string += (input[index])
    else:
        if result_string[-1] == input[index]:
            continue
        else:
            result_string += (input[index])
print(result_string)

