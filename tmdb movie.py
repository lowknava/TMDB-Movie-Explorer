import requests
url='https://api.themoviedb.org'
def search_mov()->None:
    try:
        u_title=input("Enter a movie title: ").strip()
        if u_title:
            response=requests.get(f"{url}/3/search/movie",params={"api_key":API_KEY,"query":u_title},timeout=10)
            response.raise_for_status()
            data=response.json()
            if data["results"]:
                for movie in data["results"]:
                    print(f"Movie Title: {movie['title']}\n Movie ID: {movie['id']}\n Release Data: {movie['release_date']}\n Rating: {movie['vote_average']}\n")
            else:
                print("No Movies Found...")
        else:
            print("Movie title cannot be empty!")
    except requests.exceptions.ConnectionError as e:
        print(e)
    except requests.exceptions.Timeout as e:
        print(e)   
    except requests.exceptions.JSONDecodeError as e:
        print(e)
    except KeyError:
        print("Error! One or more of the information keys for the Movie is missing")
    except requests.exceptions.HTTPError as e:
        print(e)
    except requests.exceptions.RequestException as e:
        print(e)
def popular_mov()->None:
    try:
        response=requests.get(f"{url}/3/movie/popular",params={"api_key":API_KEY},timeout=10)
        response.raise_for_status()
        data=response.json()
        if data["results"]:
            print("=====Top 10 Movies=====\n")
            for movie in data["results"][:10]:
                print(f"Movie Title: {movie['title']}\n Movie ID: {movie['id']}\n Release Data: {movie['release_date']}\n Rating: {movie['vote_average']}\n")
        else:
            print("No Popular Movies Found!")
    except requests.exceptions.ConnectionError as e:
        print(e)
    except requests.exceptions.Timeout as e:
        print(e)   
    except requests.exceptions.JSONDecodeError as e:
        print(e)
    except KeyError:
        print("Error! One or more of the information keys for the Movie is missing")
    except requests.exceptions.HTTPError as e:
        print(e)
    except requests.exceptions.RequestException as e:
        print(e)
def mov_details()->None:
    try:
        u_input=int(input("Enter a Movie ID: "))
        if u_input>0:
            response=requests.get(f"{url}/3/movie/{u_input}",params={"api_key":API_KEY},timeout=10)
            response.raise_for_status()
            data=response.json()
            genre=','.join(i['name'] for i in data['genres'])
            print(f"Movie Title: {data['title']}\n Overview: {data['overview']}\n Release Date: {data['release_date']}\n Runtime: {data['runtime']}\n Rating: {data['vote_average']}\n Origin Language: {data['original_language']}\n Genres: {genre}")
        else:
            print("Movie ID must be positive")
    except ValueError:
        print("Invalid Movie ID!")
    except requests.exceptions.ConnectionError as e:
        print(e)
    except requests.exceptions.Timeout as e:
        print(e)   
    except requests.exceptions.JSONDecodeError as e:
        print(e)
    except KeyError as e:
        print(f"Missing information in API response: {e}")
    except requests.exceptions.HTTPError as e:
        print(e)
    except requests.exceptions.RequestException as e:
        print(e)
def search_genre()->None:
    try:
        response=requests.get(f"{url}/3/genre/movie/list",params={"api_key":API_KEY},timeout=10)
        response.raise_for_status()
        data=response.json()
        for num,i in enumerate(data['genres'],start=1):
            print(f"{num}){i['name']} | Genre ID: {i['id']}")
        print()
        u_gid=int(input("Enter a Genre ID: "))
        if u_gid not in [x['id'] for x in data['genres']]:
            print("Invalid Genre ID!")
        else:
            response=requests.get(f"{url}/3/discover/movie",params={"api_key":API_KEY,"with_genres":u_gid},timeout=10)
            response.raise_for_status()
            data=response.json()
            if not data['results']:
                print("No movies found in the selected Genre!")
            else:
                for movie in data["results"][:10]:
                    print(f"Movie Title: {movie['title']}\n Movie ID: {movie['id']}\n Release Date: {movie['release_date']}\n Rating: {movie['vote_average']}\n")
    except requests.exceptions.ConnectionError as e:
        print(e)
    except requests.exceptions.Timeout as e:
        print(e)   
    except requests.exceptions.JSONDecodeError as e:
        print(e)
    except KeyError as e:
        print(f"Missing information in API response: {e}")
    except ValueError:
        print("Invalid Genre ID! Genre ID must be an integer.")
    except requests.exceptions.HTTPError as e:
        print(e)
    except requests.exceptions.RequestException as e:
        print(e)
def mov_cast()->None:
    try:
        u_id=int(input("Enter a movie ID: "))
        if u_id>0:
            response=requests.get(f"{url}/3/movie/{u_id}/credits",params={"api_key":API_KEY},timeout=10)
            response.raise_for_status()
            data=response.json()
            if data['cast']:
                for i in data['cast'][:10]:
                    print(f"Actor Name:{i['name']} , Actor Character:{i['character']}\n")
            else:
                print("The movie doesn't have any cast!")
        else:
            print("Movie ID should be positive!")
    except requests.exceptions.ConnectionError as e:
        print(e)
    except requests.exceptions.Timeout as e:
        print(e)   
    except requests.exceptions.JSONDecodeError as e:
        print(e)
    except KeyError as e:
        print(f"Missing information in API response: {e}")
    except ValueError:
        print("Invalid Movie ID")
    except requests.exceptions.HTTPError as e:
        print(e)
    except requests.exceptions.RequestException as e:
        print(e)
def main()->None:
    while True:
        print('=============TMDB Movie Explorer===============')
        print("1. Search a Movie")
        print("2. Top 10 Popular Movies")
        print("3. Movie Details")
        print("4. Search Movie by its Genre")
        print("5. View the Movie's Cast")
        print("6. Exit the application")
        print('================================================')
        try:
            ch=int(input("Enter your choice: "))
            if 1<=ch<=6:
                if ch==1:
                        search_mov()
                elif ch==2:
                    popular_mov()
                elif ch==3:
                    mov_details()
                elif ch==4:
                    search_genre()
                elif ch==5:
                    mov_cast()
                elif ch==6:
                    print("Exiting the Program...")
                    break
            else:
                print("Invalid choice!")
                continue
        except ValueError:
            print("Invalid Input!")
            continue
main()
