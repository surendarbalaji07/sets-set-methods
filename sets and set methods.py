Python 3.14.4 (v3.14.4:23116f998f6, Apr  7 2026, 09:45:22) [Clang 17.0.0 (clang-1700.6.4.2)] on darwin
Enter "help" below or click "Help" above for more information.
#sets{}
a={3,5.6,3+4j,"python",True,False}
print(a)
{False, True, 3, 'python', 5.6, (3+4j)}
type(a)
<class 'set'>
a={5,6,7,8,9,2,1}
print(a)
{1, 2, 5, 6, 7, 8, 9}
b={7,8,9}
#subset
b.issubset(a)
True
#add
a={5,6,7,8,9}
a.add(10)
a
{5, 6, 7, 8, 9, 10}
#issubset()
a={2,3,4,5,6,7,}
b={5,6,7}
b.issubset(a)
True
a.issubset(b)
False
#issuperset()
a={2,3,4,5,6,7,8}
b={2,3,4}
a.issuperset(b)
True
b.issuperset(a)
False
#union()
a={2,3,4,5}
b={4,5,6,7,8}
a.union(b)
{2, 3, 4, 5, 6, 7, 8}
b.union(a)
{2, 3, 4, 5, 6, 7, 8}
#intersection()
a={2,3,4,5,6,7}
b={4,5,6,7,8,9}
a.intersection(b)
{4, 5, 6, 7}
{4, 5, 6, 7}
{4, 5, 6, 7}
#update()
a={5,6,7,8,9,10}
b={8,9,10,11,12}
a.update(b)
a
{5, 6, 7, 8, 9, 10, 11, 12}
b
{8, 9, 10, 11, 12}
b.update(a)
b
{5, 6, 7, 8, 9, 10, 11, 12}
{5, 6, 7, 8, 9, 10, 11, 12}
{5, 6, 7, 8, 9, 10, 11, 12}
#difference()
a={4,5,6,7,8}
b={1,2,3,4,5}
a.difference(b)
{8, 6, 7}
b.difference(a)
{1, 2, 3}
#symmetric_difference()
a={3,4,5,6,7,8}
b={6,7,8,9,10}
a.symmetric_difference(b)
{3, 4, 5, 9, 10}
b.symmetric_difference(a)
{3, 4, 5, 9, 10}
a={5,6,7,8,9,10}
b={8,9,10,11,12}
#difference_update
a.difference_update(b)
a
{5, 6, 7}
b
{8, 9, 10, 11, 12}
b.difference_update(a)
b
{8, 9, 10, 11, 12}
#intersection_update
a={4,5,6,7,8,9}
b={1,2,3,4,5,6}
a.intersection_update(b)
a
{4, 5, 6}
b.intersection(a)
{4, 5, 6}
a
{4, 5, 6}
b
{1, 2, 3, 4, 5, 6}
b.intersection_update(a)
b
{4, 5, 6}
a
{4, 5, 6}
b
{4, 5, 6}
#symmetric_difference_update()
a={3,4,5,6,7,8}
b={1,2,3,4,5,6}
a.symmetric_difference_update(b)
a
{1, 2, 7, 8}
a
{1, 2, 7, 8}
b.symmetric_difference_update(a)
b
{3, 4, 5, 6, 7, 8}
#copy()
a={10,20,30,40,50}
a.copy()
{50, 20, 40, 10, 30}
#clear()
a={10,20,30,40,50}
a.clear()
a
set()
a.add(100)
a
{100}
a.add(100,70)
Traceback (most recent call last):
  File "<pyshell#89>", line 1, in <module>
    a.add(100,70)
TypeError: set.add() takes exactly one argument (2 given)
#pop()
a={7,8,9,10,11}
>>> a.pop()
7
>>> a
{8, 9, 10, 11}
>>> a.pop(2)
Traceback (most recent call last):
  File "<pyshell#94>", line 1, in <module>
    a.pop(2)
TypeError: set.pop() takes no arguments (1 given)
>>> #remove()
>>> a={7,8,9,10,11}
>>> a.remove(10)
>>> a
{7, 8, 9, 11}
>>> #discard() same as remove
>>> a={1,2,3,4,5}
>>> a.discard(4)
>>> a
{1, 2, 3, 5}
>>> #len
>>> a={5,6,7,8,9}
>>> len(a)
5
>>> #isdisjoint()
>>> a={4,5,6,7,8}
>>> b={7,8,9,10,11}
>>> a.isdisjoint(b)
False
>>> a={1,2,3,4}
>>> b={5,6,7,8}
>>> a.disjoint(b)
Traceback (most recent call last):
  File "<pyshell#112>", line 1, in <module>
    a.disjoint(b)
AttributeError: 'set' object has no attribute 'disjoint'. Did you mean: 'isdisjoint'?
>>> a.isdisjoint(b)
True
