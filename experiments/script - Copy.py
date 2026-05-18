
drive = "\\\\.\\G:" #dynamin
filed = open(drive, "rb") 

size = 512 
offs = 0
rcvd = 0
drec = False 

byte = filed.read(size)

while byte:
  
    found = byte.find(b'\xff\xd8\xff\xe0\x00\x10\x4a\x46') #dynamic
    
    if found>= 0 :
        drec=True 
        print("found JPEG at ", str(hex(found+size*offs))+ "***\n")
        
        filen= open('1\\'+str(rcvd)+'.jpg', "wb") #dynami
        filen.write(byte[found:])
                
        while drec:
            byte = filed.read(size)
            binaryfind = byte.find(b'\xff\xd9') #dynamic
            if binaryfind>=0:
                
                filen.write(byte[:binaryfind+2]) #dynamic
                filed.seek((offs+1)*size) 
                
                rcvd +=1
                filen.close()
            else: filen.write(byte)
    byte = filed.read(size)
    offs += 1
filed.close()
