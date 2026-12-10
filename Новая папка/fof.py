def go_to(tx, ty):
	while True:
		x = get_pos_x()
		y = get_pos_y()
		if x == tx and y == ty:
			return True
		moved = False
		if x < tx and can_move(East):
			move(East)
			moved = True
		elif x > tx and can_move(West):
			move(West)
			moved = True
		if not moved:
			if y < ty and can_move(North):
				move(North) 
				moved = True
			elif y > ty and can_move(South):
				move(South) 
				moved = True
		if not moved:
			for d in [North, South, East, West]:
				if can_move(d):
					move(d)
					moved = True
					break
		if not moved:
			return False
	return False

clear()


while True:
	change_hat(Hats.Dinosaur_Hat)
	if get_entity_type() != Entities.Apple:
		change_hat(Hats.Straw_Hat)
		break
	while True:
		nxt = measure()
		if nxt == None:
			break
		if not go_to(nxt[0], nxt[1]):
			break

	change_hat(Hats.Straw_Hat)





	