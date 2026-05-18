#file recovery "jpeg focused"
#نکته این کد اینه که درایو رو تو مود باینری باز میکنه
#بعدش توی باینری ها شروع میکنه پیدا کردن و تطبیق سگنچر  و امضای فایلها رو انجام میده
# بعدش با مود باینری اون باینری های پشت سر هم رو مینویسه: filen.write(byte[found:])
#we start by opening the Driive
drive = "\\\\.\\G:" #open drive as raw files
#we go ahead and open drive in "binary mode"
filed = open(drive, "rb") #python file handling
#it is important to know the binary size of the file, why? --> byte = filed.read(size)
#because: . . .
#

#other variables to search are: "size","offs","drec","rcvd"
size = 512 #for memory consumption reasons we read in 512 chunks
offs = 0
rcvd = 0
drec = False #data recover mode, usable in the while loop inside if loop

byte = filed.read(size)
#our logic is we will start looking into binary bites in the drive --> that is "filed"
#then we will read "filed", every "size" bytes(f.e. every 100 bytes) we will look for signatures of jpeg
#we use "offs" to:
#if we found a signature we will recover it by setting the recovery mode to drec = True
#after we recovred the binary we will give it a number, an id "rcvd"
#then we update the "offs" to keep in memory till wich binary we counted and will resume the recover by that numder

while byte: #keep reading the drive as binary
    #we search inside the binary file : byte = filed.read(size)
    found = byte.find(b'\xff\xd8\xff\xe0\x00\x10\x4a\x46') #file signature for jpg
    
    if found>= 0 :
        drec=True #recovery mode on
        print("found JPEG at ", str(hex(found+size*offs))+ "***\n")#where in bytes are we, it prints
        
        # search for ending signature
        filen= open('1\\'+str(rcvd)+'.jpg', "wb")# turn the rcvd bytes into string, give it .jpeg name, the " write binary"
        #we give script writing permissions
        filen.write(byte[found:])#start writing from byte number X
        
        #we started writing binary and recovery but till when shall it last? till when we find the ending binary signature useing another while loop
        
        while drec:
            byte = filed.read(size)
            binaryfind = byte.find(b'\xff\xd9')#the end signature
            
            if binaryfind>=0: #if we found the matching end signature we should start writing the end
                
                filen.write(byte[:binaryfind+2])#those two are two binary signatures for jpg ending, might vary based on the file type
                filed.seek((offs+1)*size) #? this is wat?when we are done we wanna go back to the original location
                
                #we will stop the recovery process by recieving the end signature, the next loop starts at --> size*rcvd + 512
                rcvd +=1
                filen.close()
            else: filen.write(byte)
    #we now shall update the value of byte upon susessful recovery of our first file and go to the next file
    byte = filed.read(size)#if we dont find the ending we keep reading the size = 512
    offs += 1
filed.close()

                
        