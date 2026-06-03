def save_highscore(score):

    with open(
        "data/highscore.txt",
        "w"
    ) as file:

        file.write(str(score))


def load_highscore():

    try:

        with open(
            "data/highscore.txt",
            "r"
        ) as file:

            return int(file.read())

    except:

        return 0