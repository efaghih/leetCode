class Logger:

    def __init__(self):
        self.msgHash = {}
       

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        if message not in self.msgHash or timestamp - self.msgHash[message] >= 10:
            self.msgHash[message] = timestamp
            return True
        return False




# Your Logger object will be instantiated and called as such:
# obj = Logger()
# param_1 = obj.shouldPrintMessage(timestamp,message)