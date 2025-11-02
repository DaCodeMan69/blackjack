
print("Oppgave 1.A")
class Movies:
    def __init__(self,title,release,score):
        self.title=title
        self.release=release
        self.score=score
    def get_info(self):
        info=f"{self.title} was released in {self.release} and currently has score of {self.score}"
        return info


movie_1=Movies("Inception","2010","8.8")
movie_2=Movies("The Martian","2015","8.0")
movie_3=Movies("Joker","2019","8.4")

print(f"{movie_1.title} was released in {movie_1.release} and currently has a score of {movie_1.score}")
print(f"{movie_2.title} was released in {movie_2.release} and currently has a score of {movie_2.score}")
print(f"{movie_3.title} was released in {movie_3.release} and currently has a score of {movie_3.score}")

print("Oppgave 1.B")

print(movie_1.get_info())
print(movie_2.get_info())
print(movie_3.get_info())