class bank:
	def __init__(self,name,acc_no,balance):
		self.name = name
		self.acc_no = acc_no
		self.balance = balance
	
	def deposit(self,amount):
		self.amount = amount
		if self.amount>0:
			self.balance = self.balance + self.amount
			return self.balance
		else :
			print("invalid amount")
	
	def Balance(self):
		return self.balance
	
	def withdraw(self,amount):
		self.amount = amount
		if self.amount<self.balance:
			self.balance = self.balance - self.amount
			return self.balance
		else:
			print("invalid amount")

