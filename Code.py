from data import teams


def parse_result(team):
    # win_msg = f"win:{team["result"].count("w")}".ljust(10)
    # lose_msg = f"lose:{team["result"].count("l")}".ljust(10)
    # draw_msg = f"draw:{team["result"].count("d")}".ljust(10)
    # team_name = f"name:{team["name"]}".ljust(20)
    #
    # print(team_name + win_msg + draw_msg + lose_msg)
    return {
        "name": team["name"],
        "win": team["result"].count("w"),
        "draw": team["result"].count("d"),
        "lose": team["result"].count("l")
    }
    # TODO: optimize finding count of win, draw, lose


def calculate_score(team):
    score = (team["win"] * 3) + team["draw"]
    team["score"] = score
    return team


def check_score(team):
    return team["score"] >= 50


# temp_score_board = []
# for team in teams:
#     temp_score_board.append(parse_result(team))

# Replace with map() function
temp_score_board = list(map(parse_result, teams))

# score_board = []
# for team in temp_score_board:
#     score_board.append(calculate_score(team))

# Replace with map() function
score_board = list(map(calculate_score, temp_score_board))

# for team in score_board:
#     print(team)

# passed_team = []
# for team in score_board:
#     if check_score(team):
#         passed_team.append(team)

# use filter() function
# passed_team = filter(check_score, score_board)
passed_team = list(filter(lambda t: t['score'] >= 50, score_board))

score_board = sorted(score_board, key=lambda x: x["score"], reverse=True)
for index, team in enumerate(score_board):
    print(index+1, team)
