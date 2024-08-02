import json
import pdb

# Opening JSON file
f = open('prog.json')

# returns JSON object as 
# a dictionary
data = json.load(f)
code=""
branch_count=0
# Iterating through the json
# list
def scope_crawl(i,var):
	print("crawling :3")
	#pdb.set_trace()
	#print(i['scope'])
	if('scope' in i):
		 if(var in i['scope']):
		 	#pdb.set_trace()
		 	#return 69
		 	return i['scope'][var]
	if('parent' in i):
		#print("Deeper omori!")
		return scope_crawl(i['parent'],var)

def if_handle(i, parent):#can't i get the parent from parent, why am i passing this in still...?
	print(i)
	if(len(i['child'])==2):
		print("No else")
		if(i['child'][0]['operation']=='<'):
			print(data)
			print("less block")
			#pdb.set_trace()
			print(str(scope_crawl(i,'a')))
			global branch_count
			branch_count+=1
			i['child'][0]['code']="""
	mov     eax, dword [rbp-{0}H]
        cmp     eax, dword [rbp-{1}H]
        jge     ?_00{2}""".format(scope_crawl(i,'a'),scope_crawl(i,'b'),branch_count)
		#pdb.set_trace()
		#THIS IS WHERE WE LAST WERE
		print("what happens after here?")
		i['child'][1]['scope']={}
		for x in i['child'][1]['child']:
			x['parent']=i['child'][1]
			child_handle(x,parent)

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
	elif i['title']=="assignment block":
		print("TODO, add the code here :3")
	#TODO handle when reassignment

def child_handle(chunk,parent):
	for i in chunk:
		ass=False;
		if(i=='title'):
			if(chunk['title']=='assignment block' or chunk['title']=='new assignment block'):
				print("found assignment")
				ass=True;
			elif(chunk['title']=='if block'):
				print("found if")
				#chunk['parent']=parent
				if_handle(chunk, chunk)
		elif(i=='child'):
			print("contains child")
			#chunk['parent']=parent #the parents parent
			if(chunk['child'][0]['title']=="const num."):
				print(">It is a const. assignment")
				const_assignment(chunk, chunk)
			#print(i['child'])
			#for x in i['child']:
			#	print(x)
			#	child_handle(x)
			
			child_handle(chunk['child'],0xDEADBEEF)
			#TODO, this ^^^ SCOPE WILL BE WRONG WHEN NESTED
			#this is anything that isnt caught by the other stuff
def process(chunk):
	#print(chunk)
	chunk['code']="""main:
        push rbp
        mov rbp, rsp
"""
	chunk['scope']={}#will contain a map of var names to stack offset
	chunk['parent']=None
	for i in chunk:
		#print(i)
		if(i=='child'):
			print("Found main child:")
			#print(chunk)
			#pdb.set_trace()
			for x in chunk['child']:
				x['parent']=chunk
				x['code']=""
				child_handle(x,chunk)
			break# TODO implement other functions
			#process(chunk[i])
		else:
			print("NOT what i want >:O")
			print(i)
print("x86_64/amd64")
process(data['child'])
print("Generated code, here's the new graph:")
#print(data)
def graphclean(chunk):
	for i in chunk:
		#print(i)
		if('parent' in i):
			i['parent']=None
		if('child' in i):
			graphclean(i['child'])
graphclean(data['child']['child']) #fixes circular references for printing the json

code+="""default rel
global main: function

SECTION .text   align=1 exec
"""
code+=data['child']['code']
def graphscrape(chunk):
	global code
	for i in chunk:
		#print(i)
		if('code' in i):
			code+=(' ')*8
			code+=i['code']
		if('child' in i):
			graphscrape(i['child'])
graphscrape(data['child']['child'])
print(code)
#print(json.dumps(data, indent=2, default=str))

# Closing file
f.close()

