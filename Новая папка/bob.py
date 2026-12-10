TARGET = Grounds.Coal     
clear()

def for_all(f):
	def row():
		for _ in range(get_world_size() - 1):
			for j in range(get_world_size()):
				f()
				move(East)
			f()
	jobs = []
	for _ in range(get_world_size()):
		job = spawn_drone(row)
		if job:
			jobs.append(job)
		else:
			row()
		move(North)
	for job in jobs:
		wait_for(job)   

def Dig():
	for i in range(64):
		g = get_ground_type()
		if g == TARGET or g == Grounds.Bedrock:
			return
		if not dig():
			return

while True:
	for_all(Dig)
	clear()   
