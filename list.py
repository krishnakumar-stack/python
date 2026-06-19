list_var = ['apple', 'banana', 'cherry'];
print(list_var);

#accessing list items
print(list_var[0]);
print(list_var[1]);

#changing list items
list_var[2] = 'blueberry';
print(list_var);

#adding items to a list
#append() method
#insert() method
#extend() method
list_var.append('orange');
print(list_var);
list_var.insert(1, 'grape');
print(list_var);
list_var.extend(['kiwi', 'melon']);
print(list_var);


#removing items from a list
#remove() method // removes the first occurrence of a value
#pop() method // removes an item at a specified index
#del statement // removes an item at a specified index or a slice of items
#clear() method // removes all items from the list
list_var.remove('banana');
print(list_var);
list_var.pop(2);
print(list_var);
del list_var[0];
print(list_var);
list_var.clear();
print(list_var);



