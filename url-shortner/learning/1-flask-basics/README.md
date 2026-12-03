**Flask Basics**
This is Flask Basics, Here I learned Falsk(already I used flask in my projects but they are made up AI, even I understand that code this is the one I written by my hand)



**Build Plan:** a tiny "Quote of the Day" Flask app
- [ ] `GET /` — renders an HTML page with a random quote from a hardcoded Python list
- [ ] `GET /quote` — same thing but returns JSON instead of HTML
- [ ] `GET /quote/<id>` — returns a specific quote by index, 404 if out of range
- [ ] `POST /quote` — accepts JSON `{ "text": "..." }`, appends to the in-memory list, returns 201
- [ ] Use Jinja templating for the HTML route (not raw strings)

**Must explain:** HTML vs JSON response, how Flask maps URL patterns to functions, what `<id>` in a route does, why POST returns 201 not 200.

**Commit:** `Module 01: Flask routing + Jinja templates working`



*Things That actually done*
## Rendering a html page with random quotes
***- [ ] `GET /` — renders an HTML page with a random quote from a hardcoded Python list***

>learned how to pass data from the app.py(backend) to the index.html(frontend)
>learned how to call dynamic values means call data from the UI

**return render_template("index.html", quote=random.choice(quotes.values()))**
> here the quotes.values() is perfect and everything in the code seems correct, but it does not work. As the quotes is a dictionary it returns dict values they don't have a position and cannot be called as quotes.values()[0], but here the random.choice only takes the values with positions like lists <br>
> so to make it work we need to convert the quotes.values() into list. like this <br>
>    return render_template("index.html", quote=random.choice(list(quotes.values())))<br>
>here we should use list() it is the constructor to convert some iterable into a list, the list[] should not be used<br><br>


## using jsonify() and not using it, returning json
***- [ ] `GET /quote` — same thing but returns JSON instead of HTML***
in flask returning a dict normally or by using jsonify is same, we use jsonify to explicitly convert the thing to json and even when we reuturn normally it will be implicitly converted to json<br><br>

**return jsonify(dict) and return(dict) produces same values**


## Returning a Specific Quote By Index
***- [ ] `GET /quote/<id>` — returns a specific quote by index, 404 if out of range***
>we use dict[id] to access a specific value from it means it returns a value with specific id mentioned 
> in jinja we use {%set id = 10%} to declare a varaible id and assign a value 10 to it and we can use it in the html code 
> dict[id] is same as dict.get[id]
> if we want to pass values from html to flask we need to use {{value}} and we take it as <value> inside a route in flask
