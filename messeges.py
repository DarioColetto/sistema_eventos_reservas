class Message:
	
    RED	= '\033[31m'	
    GREEN = '\033[32m'	
    YELLOW =  '\033[33m'	
    CYAN ='\033[36m'
    MAGENTA_BRIGHT =  '\033[95m'	
    RESET= '\033[0m'

    def ok(self, message:str):
        return self.GREEN + message + self.RESET
    
    def warning(self, message:str):
        return self.YELLOW + message + self.RESET
    
    def error(self, message:str):
        return self.RED + message + self.RESET
    
    def title(self, message:str):
        return self.CYAN + message + self.RESET
    
    def input(self, mess:str):
        return self.MAGENTA_BRIGHT + mess + self.RESET
    

if __name__ =='__main__':

    ms = "hola"

    print( Message().ok(ms) )
    print( Message().error(ms) )
    print( Message().warning(ms) )
    print( Message().title(ms) )
    print( Message().input(ms) )    