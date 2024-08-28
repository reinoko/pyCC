import sys, os, re
import json
import pdb

source_file = sys.argv[1]
ast_file = os.path.splitext(source_file)[0] + ".json"

#find type, then function name, then make tree node for curly
types = ('int','char')
flags = ('(',')','if','else','=','<')#rename to operators...
signals = ('{','}',';')
commands = ('return','while')
identifier = '[a-zA-Z]*' #regex match this...
literal = '[0-9]+'
ext_functions = ('printf')
strings = '"[^"]*"'
char = """'[^']*"""""
Node =	{
  "title": ""
}
root = Node.copy()
root['title']="_start"
def seeker(chain, i, fun):
	print("Processing body")
	x=0
	open_count=0
	#pdb.set_trace()
	for x in range(i+1, len(chain)):
		if chain[x][1]=='{':
			open_count+=1
			continue
		if chain[x][1]=='}' and open_count>0:
			open_count-=1
		elif chain[x][1]=='}' and open_count==0:
			print("found true end of fun.")
			break
			#pdb.set_trace()
	while i<x:
		if chain[i][1]=='while':
			print("Found while")
			whl = Node.copy()
			whl['title']="while block"
			
			
			whl['child']=[]
			comp = Node.copy()
			comp['variable1']=chain[i+2][1]#atm we will only implement when var is 1 or not
			
			whl['child'].append(comp)
			stat1 = Node.copy()
			stat1['title']="statement 1"
			stat1['child']=[]
			#pdb.set_trace()
			seeker(chain, i+4, stat1)
			whl['child'].append(stat1)
			fun['child'].append(whl)
			
			y=0
			open_b=0
			for y in range(i,len(chain)):
				if chain[y][1]=='{':
					open_b+=1
				if chain[y][1]=='}':
					open_b-=1
				if chain[y][1]=='}' and open_b==0:
					break
			#pdb.set_trace()
			i=y
			
			
			
			
			
		if chain[i][1]=='return':
			print("Found return")
			ret = Node.copy()
			ret['title']="return block"
			#pdb.set_trace()
			
			const = Node.copy()
			if chain[i+1][0]=='l':
				const['title']="const"
				const['value']=chain[i+1][1]
			elif chain[i+1][0]=='i':
				const['title']="just var"
				const['value']=chain[i+1][1]
			ret['child']=[]
			ret['child'].append(const)
			fun['child'].append(ret)
			break
		if chain[i][1]=='printf':
			ret = Node.copy()
			ret['title']="extern block"
			ret['fun']="printf"
			ret['param']=[]
			#pdb.set_trace()
			offset = 1
			while True:
				if chain[i+offset][1]==')':
					break
				offset+=1
			
			total = ""
			for a in range(i+2, i+offset):
				total+=chain[a][1]
			total=total.split(',')
			#print(total)
			#pdb.set_trace()
			ret['param']=total
			fun['child'].append(ret)
			
		if chain[i][1]=='=':
			ass = Node.copy()
			arr=False
			new=False
			#pdb.set_trace()
			if chain[i-1][1][-1]==']':#is this a generic/sized array?
				#pdb.set_trace()
				print("array var detected")#todo, check if array index or not
				arr=True
				i-=1
				
			
			if chain[i-2][1]=="int" or chain[i-2][1]=="char":#new assignment?
				print(">it's new")
				new=True
				ass['title']="new assignment block"
				ass['type']=chain[i-2][1]
			else:
				print(">it's old")
				ass['title']="assignment block"
				
			
			
			print("Found assignment")
			#
			#pdb.set_trace()
			ass['variable']=chain[i-1][1]
			
			if arr and new:
				i+=1
				ass['array']=True
			elif arr:
				i+=1
				#pdb.set_trace()
				ass['array_pos']=int(chain[i-1][1][1:-1])
			
			ass['child']=[]
			const = Node.copy()
			
			
			if chain[i+2][1]=="+":#is math?
				print("addition found")
				ops =(chain[i+1], chain[i+3])
				res = []
				const['title']="addition"
				const['child']=[]
				
				#oc2 = Node.copy()
				for b in ops:
					oc1 = Node.copy()
					if(b[0]=="l"):#integer
						oc1["title"]="const"
						oc1["value"]=b[1]
					else:#var
						oc1["title"]="just var"
						oc1["value"]=b[1]
					res.append(oc1)
						
				const['child'].append(res[0])
				const['child'].append(res[1])
				ass['child'].append(const)
				#pdb.set_trace() 
			else:
				
				#pdb.set_trace() ##########################
				if chain[i+1][0]=='i':
					const['title']="var"
				else:
					const['title']="const"
				const['value']=chain[i+1][1]
				ass['child'].append(const)
			fun['child'].append(ass)
			i+=2
		if chain[i][1]=='if':
			print("Found if")
			iff = Node.copy()
			iff['title']="if block"
			iff['child']=[]
			comp = Node.copy()
			comp['variable1']=chain[i+2][1]
			comp['variable2']=chain[i+4][1]
			comp['operation']=chain[i+3][1]
			iff['child'].append(comp)
			stat1 = Node.copy()
			stat1['title']="statement 1"
			stat1['child']=[]
			#pdb.set_trace()
			seeker(chain, i+6, stat1)
			iff['child'].append(stat1)
			fun['child'].append(iff)
			
			y=0
			open_b=0
			for y in range(i,len(chain)):
				if chain[y][1]=='{':
					open_b+=1
				if chain[y][1]=='}':
					open_b-=1
				if chain[y][1]=='}' and open_b==0:
					break
			#pdb.set_trace()
			i=y
		i+=1
		#print (json.dumps(root, indent=2, default=str))
def funHandler(chain,i, current):
	print("Processing function")
	fun = current['child']
	fun["title"]=chain[i+1][1]
	fun["type"]=chain[i][1]
	#handles funciton inputs here later
	for x in range(i,len(chain)):
		if chain[x][1]=='{':
			#we now enter the function body
			fun['child']=[]
			seeker(chain, x, fun)
			break
		
	

with open(source_file, 'r') as infile, open(ast_file, 'w') as outfile:
    source = infile.read().replace('(',' ( ').replace(')',' ) ').replace(';',' ;').replace('()','( )').replace('=',' = ').replace('[',' [').replace(']','] ').strip().split()
    #atomizing
    s= source
    print("Lexing...")
    print(s)
    chain = []
    for i in range(0, len(source)):#the lexer
    	
    	if s[i] in types:
    		print("T: "+s[i])
    		chain.append(('t',s[i]))
    		continue
    	
    	if s[i] in flags:
    		print("F: "+s[i])
    		chain.append(('f',s[i]))
    		continue
    	if s[i] in signals:
    		print("S: "+s[i])
    		chain.append(('s',s[i]))
    		continue
    	if s[i] in commands:
    		print("C: "+s[i])
    		chain.append(('c',s[i]))
    		continue
    	if re.search(literal,s[i]):
    		print("L: "+s[i])
    		chain.append(('l',s[i]))
    		continue
    	if re.search(char, s[i]):
    		print("char or some shit")
    		print(s[i])
    		chain.append(('t',s[i]))
    		continue
    	if re.search(strings, s[i]):
    		print("strings or some shit")
    		print(s[i])
    		chain.append(('f',s[i]))
    		continue
    	if re.search(identifier,s[i]):
    		if s[i] in ext_functions:
    			print("E: "+s[i])
    			chain.append(('e',s[i]))
    		else:
    			print("I: "+s[i])
    			#chain.append(('i',s[i]))
    			if s[i+1]=='"':
    				chain.append(('STR',s[i]+' "'))
    			else:
    				chain.append(('i',s[i]))
    			i+=1
    		continue
    	
    	
    print(chain)#print the token chain
    c=chain
    #the parser
    print("Parsing...")
    current = root
    for i in range(0,len(chain)):
    	if c[i][0]=='t' and ("(" in c[i+2][1]):#this is a function
    		fun =Node.copy()
    		current['child']=fun
    		funHandler(chain,i,current)
    		if "main" in c[i+1][1]:
    			break
    print("All done :3")
    #print(root)
    print (json.dumps(root, indent=2, default=str))
    outfile.write(json.dumps(root, indent=2, default=str))
    		
    		
    	
    	
    	
    	
    	
    	
    	
