import sys, os, re
import json

source_file = sys.argv[1]
assembly_file = os.path.splitext(source_file)[0] + ".s"

#find type, then function name, then make tree node for curly
types = ['int']
flags = ('(',')','if','else')
signals = ('{','}',';')
commands = ['return']

Node =	{
  "title": "",
  "child-l": None,
  "child-r": None,
  "value":None,
  "type":""
}
root = Node.copy()
root['title']="_start"
def seeker(chain, i, fun):
	print("I walk through the body until I find return")
	i=i+3
	while True:
		if chain[i][1]=='return':
			print("Found return")
			ret = Node.copy()
			ret['title']="return block"
			const = Node.copy()
			const['title']="const num."
			const['value']=chain[i+1][1][:-1]#clip off semicolon
			ret['child-l']=const
			fun['child-l']=ret
			break
def funHandler(chain,i, current):
	print("I eat functions")
	fun = current['child-l']
	fun["title"]=chain[i+1][1]
	#handles funciton inputs here later
	if chain[i+2][1]=='{':
		print("found front")
		#we now enter the function body
		body = Node.copy()
		body["title"]="fun. body"
		fun["child-l"]=body
		seeker(chain, i, fun)
		
	

with open(source_file, 'r') as infile, open(assembly_file, 'w') as outfile:
    source = infile.read().strip().split()
    s= source
    print(source)
    chain = []
    for i in range(0, len(source)):#the lexer
    	if s[i] in types:
    		print("Type: "+s[i])
    		chain.append(('t',s[i]))
    		continue
    	if s[i].endswith(flags):
    		print("Flags: "+s[i])
    		chain.append(('f',s[i]))
    		continue
    	if s[i].endswith(signals):
    		print("Signals: "+s[i])
    		chain.append(('s',s[i]))
    		continue
    	if s[i] in commands:
    		print("Commands: "+s[i])
    		chain.append(('c',s[i]))
    		continue
    print(chain)
    c=chain
    #the parser
    
    current = root
    for i in range(0,len(chain)):
    	
    	if c[i][0]=='t' and ("(" in c[i+1][1]):#this is a function
    		fun =Node.copy()
    		current['child-l']=fun
    		funHandler(chain,i,current)
    		if "main" in c[i+1][1]:
    			break
    print("All done :3")
    print(root)
    print (json.dumps(root, indent=2, default=str))
    		
    		
    	
    	
    	
    	
    	
    	
    	
