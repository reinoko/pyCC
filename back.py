import json
import pdb
import sys
# Opening JSON file
source_file = sys.argv[1]
f = open(source_file)


# returns JSON object as 
# a dictionary
data = json.load(f)
code=""
branch_count=0
# Iterating through the json
def graphclean(chunk):
	for i in chunk:
		#print(i)
		if('parent' in i):
			i['parent']=None
		if('child' in i):
			graphclean(i['child'])

def scope_crawl(i,var):
	#print("crawling :3")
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
def extern_handle(i):
	#pdb.set_trace()
	if len(i['param'])==1:
		i['code']="""lea     rdi, [rbp-{0}H]	;extern begin
        mov     eax, 0
        call    {1}	;extern end
""".format(scope_crawl(i,i['param'][0]),i['fun'])
	else:
		print("multiple param detected")##todo, handle when parameter is int OR text
		i['code']="""mov     esi, dword [rbp-{1}H] ;extern multi
        lea     rdi, [rbp-{0}H]
        mov     eax, 0
        call    {2}	;extern multi end
""".format(scope_crawl(i,i['param'][0]),scope_crawl(i,i['param'][1]),i['fun'])



def furthest_code(tree):#black magic
	#best = None
	#if('child' in tree and 'code' in tree):
	#	best = furthest_code(tree['child'][len(tree['child'])-1])
	#elif('child' in tree):
	#	return furthest_code(tree['child'][len(tree['child'])-1])
	if('child' not in tree and 'code' in tree):
		return tree
	elif ('child' in tree):
		if ('child' not in tree['child'][len(tree['child'])-1]):#we want to get the deepest that has code and no children but keep drilling down without getting stuck
			return tree
		else:
			return furthest_code(tree['child'][len(tree['child'])-1])
		

def while_handle(i):
	print("handling while loop")
	#pdb.set_trace()
	global branch_count
	branch_count+=1
	i['child'][0]['branch_cmp']=branch_count
	branch_count+=1
	i['child'][0]['branch_start']=branch_count
	i['child'][0]['code']="""
        jmp     ?_00{0} ;goto while cmp section
?_00{1}: ;start while
""".format(i['child'][0]['branch_cmp'],i['child'][0]['branch_start'])
	
	i['child'][1]['scope']={}
		#pdb.set_trace()
	i['child'][1]['scope']['BASE']=i['parent']['scope']['BASE']#TODO THIS WILL LIKELY NOT WORK WHEN DRILLING DOWN?? We want to inherit the current stack position
	i['child'][1]['parent']=i
	y=None
	for x in i['child'][1]['child']:
		x['parent']=i['child'][1]
		#pdb.set_trace()
		x['code']=''
		#x['ecode']=''
		child_handle(x,x)
		y=x#will set the last child as the child to add end code to
	#put the branch flag
	g = furthest_code(y)#todo may have to migrate this to the if handler as well
	#pdb.set_trace()
	#i['child'][1]['child'][len(i['child'][1]['child'])-1]['code']+="""
	#todo, research this further, seems brittle
	 
	g['code']+="""
?_00{0}:;while cmp endcode
        cmp     dword [rbp-{1}H], 0
        jnz     ?_00{2} ;while cmp done
""".format(i['child'][0]['branch_cmp'],scope_crawl(i,i['child'][0]['variable1']),i['child'][0]['branch_start'])
	
def if_handle(i, parent):#can't i get the parent from parent, why am i passing this in still...?
	#print(i)
	if(len(i['child'])==2):
		print("No else")
		if(i['child'][0]['operation']=='<'):
			#print(data)
			print("less block")
			#pdb.set_trace()
			global branch_count
			branch_count+=1
			i['child'][0]['branch']=branch_count
			
			i['child'][0]['code']="""
        mov     eax, dword [rbp-{0}H]	;if start
        cmp     eax, dword [rbp-{1}H]
        jge     ?_00{2}	;if exit to endcode
""".format(scope_crawl(i,i['child'][0]['variable1']),scope_crawl(i,i['child'][0]['variable2']),i['child'][0]['branch'])#todo fix this
		print("what happens after here?")
		i['child'][1]['scope']={}
		#pdb.set_trace()
		i['child'][1]['scope']['BASE']=i['parent']['scope']['BASE']#TODO THIS WILL LIKELY NOT WORK WHEN DRILLING DOWN?? We want to inherit the current stack position
		i['child'][1]['parent']=i
		#pdb.set_trace()
		for x in i['child'][1]['child']:
			x['parent']=i['child'][1]
			#pdb.set_trace()
			x['code']=''
			#x['ecode']=''
			child_handle(x,parent)
		#pdb.set_trace()
		#print("WHAT THE HALLLLL")
		i['child'][1]['child'][len(i['child'][1]['child'])-1]['code']+="""
?_00{}:;if endcode
""".format(i['child'][0]['branch'])
		#i['ecode']="""
#?_00{}:
#""".format(i['child'][0]['branch'])
def var_assignment(i):
	print("handling the var ass")
	if i['child'][0]['title']=='addition':
		print("handling var addition")
		#pdb.set_trace()
		i['code']="""mov     edx, dword [rbp-{0}H]	;var assignment add
        mov     eax, dword [rbp-{1}H]
        add     eax, edx
        mov     dword [rbp-{2}H], eax	;var done
""".format(scope_crawl(i,i['child'][0]['child'][0]['value']),scope_crawl(i,i['child'][0]['child'][1]['value']),scope_crawl(i,i['variable']))
	else:
	#todo handle new and old later
	#pdb.set_trace()
		i['code']="""mov     eax, dword [rbp-{1}H]	;var assignment
mov     dword [rbp-{0}H], eax	;var done
""".format(scope_crawl(i,i['variable']),scope_crawl(i,i['child'][0]['value']))
	
def const_assignment(i,parent):
	print("handling the const ass")
	if i['title']=="new assignment block":
		print("adding to scope list")#we know ass blocks dont have their own scope, it is the containing function/braces
		#the parents parent
		if('array' in i):
			print("array found")
			i['parent']['scope'][i['variable']]=i['parent']['scope']['BASE']
			i['parent']['scope']['BASE']+=len(i['child'][0]['value'])
			#pdb.set_trace()
			
			table = []
			for item in i['child'][0]['value'][1:-1]:
				table.append(item.encode('utf-8').hex())
			print(table)
			table.reverse()
			final=''.join(table)
			i['code']="""mov     dword [rbp-{0}H], {1}	;const assignment array
        mov     byte [rbp-{2}H], 0	;const end
""".format(scope_crawl(i,i['variable']),final+"H",abs(scope_crawl(i,i['variable'])-len(i['child'][0]['value'])))
		else:
			i['parent']['scope'][i['variable']]=i['parent']['scope']['BASE']
			i['parent']['scope']['BASE']+=4
		#pdb.set_trace()
		#scope.append({"a":69})
	#chunk['scope'].append({"a":0})
	#todo we need to know when the assignment is new or shares a higher scope
	#print(i)
			i['code']="""mov     dword [rbp-{0}H], {1}	;const assignment /end
""".format(i['parent']['scope'][i['variable']],i['child'][0]['value'])


	elif i['title']=="assignment block":#Let's only support addition assignment for existing vars
		#print("TODO, add the code here :3")
		
		if i['child'][0]['title']=="addition":#docs, i dont think there is a higher level way of dealing with this on x86. Adding a const value to a value in memory is a completely diff operation to just an assignment of a value. Is there a higher level way of splitting handing const value vs just var?
			print("Handling addition")
			#todo fix the code, when adding to the same var it is useless to mov the value to the same slot.
			#we are assuming we are only ever handling adding vars to numbers, nothing else atm
			
			i['code']="""mov     eax, dword [rbp-{0}H]	;const ass addition
        add     eax, {1}
        mov     dword [rbp-{2}H], eax			;const end
""".format(scope_crawl(i,i['child'][0]['child'][0]['value']),i['child'][0]['child'][1]['value'], scope_crawl(i,i['variable']))
			#pdb.set_trace()
		else:
		
			if len(i['child'][0]['value'])==(1+2):#account for the stupid quotes
				i['code']="""mov     byte [rbp-{0}H], {1}	;const smth \end
""".format(scope_crawl(i,i['variable']),i['child'][0]['value'])
			else:
				i['code']="""mov     dword [rbp-{0}H], {1}	;const smth \end
""".format(scope_crawl(i,i['variable']),i['child'][0]['value'])
	#TODO handle when reassignment
	elif i['title']=="return block":#Todo, there is probably a better spot for this
		print("adding ret code")
		i['code']="""mov     eax, {0}	;ret block
        leave
        ret	;ret end
""".format(i['child'][0]['value'])

def ret_handle(chunk):
	#pdb.set_trace()
	if(chunk['child'][0]['title']=='const'):
		const_assignment(chunk,None)
	elif(chunk['child'][0]['title']=='just var'):
		print("adding ret code for var")
		chunk['code']="""mov     eax, dword [rbp-{0}H]	;ret block var
        leave
        ret	;ret block var end""".format(scope_crawl(chunk,'c'))

def child_handle(chunk,parent):#this should only be called when scope opens up, not for assignments etc..
	if(chunk['title'].startswith("statement")):#skip this, dont drill into statements, they will be passed by their corresponding function, probably stop this from being called at all...
		print("SKIP WHEN DOES THIS GAME GET GOOD")
		return
	for i in chunk:
		if(i=='title'):
			if(chunk['title']=='assignment block' or chunk['title']=='new assignment block'):
				print("found assignment")
				if 'child' in chunk['child'][0]:
					if chunk['child'][0]['child'][1]['title']=='const':
						const_assignment(chunk, chunk)
						continue
				if chunk['child'][0]['title']=='const':
					const_assignment(chunk, chunk)
				else:
					var_assignment(chunk)
			elif(chunk['title']=='if block'):
				print("found if")
				#chunk['parent']=parent
				#pdb.set_trace()
				if_handle(chunk, chunk)
			elif(chunk['title']=='extern block'):
				extern_handle(chunk)
			elif(chunk['title']=='while block'):
				while_handle(chunk)
			elif(chunk['title']=='return block'):
				ret_handle(chunk);
				print("found return")
			
#		elif(i=='child'):
#			print("contains child")
#			#chunk['parent']=parent #the parents parent
#			if(chunk['child'][0]['title']=="const num."):
#				print(">It is a const. assignment")
#				const_assignment(chunk, chunk)
#			#print(i['child'])
#			#for x in i['child']:
#			#	print(x)
#			#	child_handle(x)
#			#pdb.set_trace()
#			for x in chunk['child']:
#				x['parent']=chunk
#				child_handle(x,0xDEADBEEF)
			#TODO, this ^^^ SCOPE WILL BE WRONG WHEN NESTED
			#this is anything that isnt caught by the other stuff
def process(chunk):
	#print(chunk)
	chunk['code']="""main:
        push	rbp
        mov	rbp, rsp
        sub     rsp, 64
"""
	chunk['scope']={}#will contain a map of var names to stack offset
	chunk['scope']['BASE']=0
	chunk['parent']=None
	for i in chunk:
		#print(i)
		if(i=='child'):
			print("Found main child:")
			#print(chunk)
			#pdb.set_trace()
			for x in chunk['child']:
				x['parent']=chunk#correct
				x['code']=""
				#x['ecode']=""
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

graphclean(data['child']['child']) #fixes circular references for printing the json

code+="""default rel
global main: function

SECTION .text   align=1 exec
extern printf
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
f2 = open("prog.s", "w")
f2.write(code)
f2.close()
#print(json.dumps(data, indent=2, default=str))

# Closing file
f.close()

