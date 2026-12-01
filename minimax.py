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
			best_eval = max(best_eval,eval)
			alpha = max(alpha,eval)
		else:
			best_eval = min(best_eval,eval)
			beta = min(beta,eval)

		if (alpha>=beta):
			break
	return best_eval

total =0

while total<20:
	human_move = int(input("Enter your move (1,2 or 3)"))
	while human_move not in [1,2,3]:
		human_move = int(input("Enter your move (1,2 or 3)"))
	total+=human_move
	print(f"Total after your move: {total}")

	if (total>=20):
		print("You Win!")
		break

	print("AI is making its move...")

	best_move = max(
		(minimax(total+i,False,-float('inf'),float('inf')),i) 
		for i in [1,2,3]
		)[1]
	total += best_move
	print(f"AI adds {best_move}. Total is now {total}")

	if (total>=20):
		print("AI Wins!")
		break