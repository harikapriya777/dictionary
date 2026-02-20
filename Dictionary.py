Python 3.13.9 (tags/v3.13.9:8183fa5, Oct 14 2025, 14:09:13) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Dict{}
a={"name":"Harika","Year":2026,"month":2}
print(a)
{'name': 'Harika', 'Year': 2026, 'month': 2}
type(a)
<class 'dict'>
b={"name","year","month"}
type(b)
<class 'set'>


#keys Values Items
a={"name":"Harika","Year":2026,"month":2}
a.keys()
dict_keys(['name', 'Year', 'month'])
a.values()
dict_values(['Harika', 2026, 2])
a.items()
dict_items([('name', 'Harika'), ('Year', 2026), ('month', 2)])


#accessing
a={"year":2026,"date":20}
a["year"]
2026
a[2026]
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    a[2026]
KeyError: 2026
#here we should give only key if we give value it will get error


#update _ it will update one or more but we should give only single flower bracket
a={"name":"harika","city":"vija"}
a.update({"mailid":"harika@gmail.com"})
a
{'name': 'harika', 'city': 'vija', 'mailid': 'harika@gmail.com'}
a.update({"date":20},{"month":2})
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    a.update({"date":20},{"month":2})
TypeError: update expected at most 1 argument, got 2
>>> a.update({"date":20,"month":2})
>>> a
{'name': 'harika', 'city': 'vija', 'mailid': 'harika@gmail.com', 'date': 20, 'month': 2}
>>> 
>>> 
>>> #setdefault
>>> a={"date":2,"hour":1,"sec":2}
>>> a.setdefault("date",20)
2
>>> a
{'date': 2, 'hour': 1, 'sec': 2}
>>> 
>>> a.setdefault("time",6)
6
>>> a
{'date': 2, 'hour': 1, 'sec': 2, 'time': 6}
>>> 
>>> 
>>> #pop popitem
>>> a={"colour":"black","food":"biryani"}
>>> a.pop()
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
>>> a.pop("colour")
'black'
>>> a
{'food': 'biryani'}
>>> b={"year":2026,"month":2,"date":20,"time":6}
>>> b.popitem()
('time', 6)
>>> #here popitem removes the last item in the set
