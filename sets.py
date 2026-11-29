# empty set
# set is list with no duplicates and no order 
empty_set = set()
print(empty_set)

characters = set('letters')
print(characters)

ratings = {1,2,3,4,5,6}

if 1 in ratings:
    print(' 1 exists in ratings')
else:
    print('1 does not exist in the set ratings')


# skills set 
skills = {'Python', 'Java', 'Software Design'}
print(skills)
# add 
skills.add('C')
print(skills)
# remove 
skills.remove('Java')
print(skills)
if 'Python' in skills:
    skills.remove('Python')
print(skills)
# discard 
skills.discard('Java') # no error if element does not exist in the skills set using discard 
#pop 
skill=skills.pop()
print(f"popped element = {skill}")
# skills after poping 
print(skills)
# add new elements just for iteration
skills.add('DSA')
skills.add('Python')
print(f"skills = {skills}")
# iterate over a set 
for skill in skills:
    print(skill)
# set comperahension
tags = {'Django','Pandas','Numpy'} 
lowercase_tags = set()
print(lowercase_tags)
for item in tags:
    lowercase_tags.add(item.lower())
print(lowercase_tags)

# now with list comperehenasion
#empty againg 
lowercase_tags=set()
print(f"lowercase_tags={lowercase_tags}")

# same thing add to the set 
lowercase_tags = set(map(lambda tag : tag.lower(),tags))
print(lowercase_tags)

# union, intersection, difference , symmeteric difference , subset , proper subset , superset , disjoint sets 
s1 = {'Python','Java'}
s2 = {'C#','Java'}
#union
print(s1.union(s2))
#intersection
print(s1.intersection(s2))
print(s1.difference(s2))
print(s2.difference(s1))
# subset and proper subset 
s1 = {1,2,3}
s2 = {1,2,3,4,5}
print(s1 <  s2 ) # subset True , s1 is subset of s2 
print(s2 < s1 ) # subset is s2 a subset of s1  -> False 
# disjoint 
print(s1.isdisjoint(s2 ))

s3 = {4,5,6}
print(s1.isdisjoint(s3 ))