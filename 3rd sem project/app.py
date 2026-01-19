from flask import Flask , render_template , request
import requests

app=Flask(__name__)

google_books_url="https://www.googleapis.com/books/v1/volumes"

@app.route("/")
def home():
    print("hello")
    return render_template('index.html')
@app.route("/about")
def about():
    return render_template('about.html')
@app.route('/result',methods=['POST'])
def search():
    query=request.form.get('query','').strip() 
    if not query:
        return render_template('index.html', error='Please enter a search term')

    # Detect if it's ISBN (all digits, maybe with dashes)
    if query.replace('-', '').isdigit():
        books = search_google_books(f"isbn:{query}")
    else:
        books = search_google_books(query)
    return render_template('result.html',books=books,query=query)

def search_google_books(query, max_results=20):
    params = {'q': query, 'maxResults': max_results}
    try:
        res = requests.get(google_books_url, params=params, timeout=10)
        res.raise_for_status()
        data = res.json()
        items = data.get('items', [])
        results = []

        for it in items:
            info = it.get('volumeInfo', {})
            sale = it.get('saleInfo', {})
            industry = info.get('industryIdentifiers', [])
            isbn = None
            for iden in industry:
                if iden.get('type') in ('ISBN_13', 'ISBN_10'):
                    isbn = iden.get('identifier')
                    break

            price = None
            if 'listPrice' in sale:
                lp = sale.get('listPrice', {})
                amount = lp.get('amount')
                currency = lp.get('currencyCode')
                if amount and currency:
                    price = f"{amount} {currency}"
                elif amount:
                    price = str(amount)

            results.append({
                'title': info.get('title'),
                'authors': ', '.join(info.get('authors', [])) if info.get('authors') else "Unknown",
                'publisher': info.get('publisher', "Unknown"),
                'publishedDate': info.get('publishedDate', "N/A"),
                'description': info.get('description', "No description available."),
                'thumbnail': info.get('imageLinks', {}).get('thumbnail') if info.get('imageLinks') else None,
                'infoLink': info.get("infoLink"),
                'isbn': isbn,
                'price': price,
                'avgRating': info.get('averageRating', "Not rated")
            })
        return results

    except Exception as e:
        print("Google Books API error:", e)
        return []

@app.route('/books')
def books():
    return render_template('books.html')
@app.route('/author')
def author():
    return render_template('author.html')
@app.route('/genre', methods=['POST'])
def genre_search():
    genre = request.form.get('genre')
    if not genre:
        return render_template('index.html', error='Genre not found.')

    # Smarter genre query
    query = f"subject:{genre}"
    books = search_google_books(query)
    return render_template('result.html', books=books, query=genre)
if __name__=='__main__':
    app.run(debug=True)