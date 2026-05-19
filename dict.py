Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict[]
#dict{}
a={"name":"gayathri","year":"2026","month":"may"}
a["name"]
'gayathri'
a.keys()
dict_keys(['name', 'year', 'month'])
a.values()
dict_values(['gayathri', '2026', 'may'])
a.items()
dict_items([('name', 'gayathri'), ('year', '2026'), ('month', 'may')])
a={"date":19,"month":5,"day":"tuesday"}
a
{'date': 19, 'month': 5, 'day': 'tuesday'}
a.update({"name":"gayathri"},{"year":2026}
a
         
SyntaxError: '(' was never closed
a={"city":"vja"}
         

a={"college":"ur","branch":"cse"}
         
a.pop()
         
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop("college")
         
'ur'


a
         
{'branch': 'cse'}
a="name":"gayathri","mailid":gayathri@codegnan.com
         
SyntaxError: invalid syntax
#copy,clear,upadte
         
a={"city":"vja","state":'ap'}
         
a.get("city")
         
'vja'
a.copy()
         
{'city': 'vja', 'state': 'ap'}
a.clear()
         
a.update()
...          
>>> a={"idnos":[10,20,30],"names":["ganesh","suresh","mahesh"],"marks":[75,89,96]}
...          
>>> print(a)
...          
{'idnos': [10, 20, 30], 'names': ['ganesh', 'suresh', 'mahesh'], 'marks': [75, 89, 96]}
>>> type(a)
...          
<class 'dict'>
>>> a.keys()
...          
dict_keys(['idnos', 'names', 'marks'])
>>> a.values()
...          
dict_values([[10, 20, 30], ['ganesh', 'suresh', 'mahesh'], [75, 89, 96]])
>>> a.items()
...          
dict_items([('idnos', [10, 20, 30]), ('names', ['ganesh', 'suresh', 'mahesh']), ('marks', [75, 89, 96])])
>>> a={"name":"gayathri","city":"vja"}
...          
>>> print(a)
...          
{'name': 'gayathri', 'city': 'vja'}
>>> a={"name":"gayathri","city":"vja","name":"gayathri"}
...          
>>> print(a)
...          
{'name': 'gayathri', 'city': 'vja'}
>>> a={"name":"gayathri","city":"vja","name1":"gayathri"}
...          
>>> print(a)
...          
{'name': 'gayathri', 'city': 'vja', 'name1': 'gayathri'}
