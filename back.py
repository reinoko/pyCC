import json

# Opening JSON file
f = open('prog.json')

# returns JSON object as 
# a dictionary
data = json.load(f)
code=""
# Iterating through the json
# list
def const_assignment(i,parent):
	print("handling the const ass")
	if i['title']=="new assignment block":
		print("adding to scope list")#we know ass blocks dont have their own scope, it is the containing function/braces
		#the parents parent
		i['parent']['scope'][i['variable']]=len(i['parent']['scope'])*4
		#scope.append({"a":69})
	#chunk['scope'].append({"a":0})
	#todo we need to know when the assignment is new or shares a higher scope
	#print(i)
		i['code']="""mov     dword [rbp-{0}H], {1}
""".format(i['parent']['scope'][i['variable']],i['child'][0]['value'])
	#TODO handle when reassignment

def child_handle(chunk,parent):
	for i in chunk:
		ass=False;
		if('title' in i):
			if(i['title']=='assignment block' or i['title']=='new assignment block'):
				print("found assignment")
				ass=True;
			elif(i['title']=='if block'):
				print("found if")
		if('child' in i):
			print("contains child")
			i['parent']=parent #the parents parent
			if(i['child'][0]['title']=="const num."):
				print(">It is a const. assignment")
				const_assignment(i, chunk)
			#print(i['child'])
			#for x in i['child']:
			#	print(x)
			#	child_handle(x)
			
			child_handle(i['child'],i)
			#TODO, this ^^^ SCOPE WILL BE WRONG WHEN NESTED
			#this is anything that isnt caught by the other stuff
def process(chunk):
	#print(chunk)
	chunk['code']="""push rbp
mov rbp, rsp
"""
	chunk['scope']={}#will contain a map of var names to stack offset
	chunk['parent']=None
	for i in chunk:
		#print(i)
		if(i=='child'):
			print("Found main child:")
			
			child_handle(chunk[i],chunk)
			#process(chunk[i])
		else:
			print("WAHHHH")
print("x86_64/amd64")
process(data['child'])
print("Generated code, here's the new graph")
#print(data)
def graphclean(chunk):
	for i in chunk:
		#print(i)
		if('parent' in i):
			i['parent']=None
		if('child' in i):
			graphclean(i['child'])
graphclean(data['child']['child']) #fixes circular references

code+=data['child']['code']
def graphscrape(chunk):
	global code
	for i in chunk:
		#print(i)
		if('code' in i):
			code+=i['code']
		if('child' in i):
			graphclean(i['child'])
graphscrape(data['child']['child'])
print(code)
#print(json.dumps(data, indent=2, default=str))

# Closing file
f.close()

