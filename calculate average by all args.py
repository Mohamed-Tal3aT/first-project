def average(*args):
    # إذا تم تمرير عنصر واحد وهو list أو tuple أو set أو str
    if len(args) == 1 and isinstance(args[0], (list, tuple, set, str)):
        items = args[0]
    else:
        items = args

    # تحويل العناصر إلى قائمة (في حال كانت string ستتعامل مع كل حرف)
    try:
        numbers = [float(x) for x in items]
    except (ValueError, TypeError):
        return "Error: All elements must be numbers."

    if not numbers:
        return "Error: No numbers to average."

    return sum(numbers) / len(numbers)
    
   
print(average(1, 2, 3, 4, 5)) 
print(average([1, 2, 3, 4, 5])) 
print(average((1, 2, 3, 4, 5))) 
print(average({1, 2, 3, 4, 5}))  

print(average([])) 

print(average("Hello")) 
print(average(1, 2, 3, 4, "5")) 

print(average())#done
