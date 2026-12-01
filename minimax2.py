
def minimax(total,is_ai_turn,alpha,beta):
	if total>=20:
		if is_ai_turn:
			return -1
		else:
			return 1

	if is_ai_turn:
		best_eval = -float('inf')
	else:
		best_eval = float('inf')

	for i in range(1,4):
		eval = minimax(total+i,not is_ai_turn,alpha,beta)

		if is_ai_turn:
			best_eval = max(best_eval,eval);
			alpha = max(eval,alpha)
		else:
			best_eval = min(best_eval,eval)
			beta = min(beta,eval)
		if alpha>=beta:
			break
	return best_eval

total=0

while (total<20):
	human_move = int(input("Enter the move(1,2 or 3)"))
	while human_move not in [1,2,3]:
		print("Enter a valid move please!")
		human_move = int(input("Enter the move(1,2 or 3)"))
	total+=human_move
	print("After Human,",total)

	if (total>=20):
		print("Human Wins")

	ai_move = max(
		(minimax(total+i,False,-float('inf'),float('inf')),i)
		for i in [1,2,3])[1]
	total+=ai_move
	print("After AI,",total)

	if (total>=20):
		print("AI Wins!")


