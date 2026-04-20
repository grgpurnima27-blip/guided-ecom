# Using UV to Create Project

uv is a new and super fast virtual env manager to work with python, unlike virtualenv you donot have to
activate and deactivate your virtualenv, using uv


## Basic uv commands 
- `uv add django ` this install django in uv environment 
- `uv sync` this command is used to install deps from   `pyproject.toml` file

## pyproject.toml 
it is a file that contains dependencies needed for your project 
it is as similar as `requirements.txt` file we used to create by 
manually doing `pip freeze > requirements.txt`, but in this case `uv` manages this for us.


## Download uv in your laptop

[download uv](https://docs.astral.sh/uv/getting-started/installation/#installation-methods)

## clone this Project

```bash
git clone git@github.com:kushalsubedi/guided-ecom.git
```

## install dependencies in your project

`uv sync`
this is similar to `pip install -r requirements.txt` but a `uv` way of doing it.


## Day 2 
pull this project first in your cloned project to sync it with mine which is in github, following the commands below. 

1. If you haven't already cloned then clone it 
2. create a branch for you to work on example : `git checkout -b purnima/ecom`
you will work in your branch while `main` branch will be untouched, and it will only contain things that i have added

3. run this command everytime after i update the proejct 
first checkout to main branch `git checkout main` and then`git pull origin main`
so that my changes will also be reflected in your local machine.

[!NOTE]
Check settings.py file everytime in main branch their will also be documented things. 

[!WARNING]
donot pull main branch directly in your branch, since main branch donot have things for you, it will be maintained by [kushalsubedi](https://github.com/kushalsubedi), and if you pull it directly to your branch merge conflicts will likely to occour. so be cautious. 


## (Tailwind Css config)
```python
COMPRESS_ROOT = BASE_DIR / 'static'

COMPRESS_ENABLED = True

STATICFILES_FINDERS = ('compressor.finders.CompressorFinder',)
```
update this code in your  `settings.py` file


## create a folder and a file 
```
static
└── src
    └── input.css
```
*Now lets create a view and route to check if our setup is working*
*in your app add following view after setting up things*
```
#ecom_products/views.py
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')
    # create index.html inside template in your root directory
```
## create a directory called frontend
we will use this directory for our `tailwindcss` stuffs
## install nodejs 
- open powersell and run as administrator and paste following commands
`winget install OpenJS.NodeJS.LTS`
close the powersell and open your default terminal and check
```bash
node -v
npm -v
```
it must show something not in red
some versions 

then run folloeing command
```bash
corepack enable
corepack prepare yarn@stable --activate
yarn -v
```

now cd into your frontend folder 
`cd frontend`

and follow following Command 
`
yarn init -y
`
this creates `package.json` file it is similar to out python `pyproject.toml`

```bash
yarn add -D tailwindcss postcss autoprefixer
yarn tailwindcss init -p
```
this will create 
`tailwind.config.js and 
postcss.config.js`
files 
## configure tailwind css 
open `tailwind.config.js` and paste following code
*replace your code with this*
```
module.exports = {
  content: [
    "../templates/**/*.html",
    "../ecom_products/**/*.html"
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

## Add this code in your 
`static/src/input.css`

```css
@tailwind base;
@tailwind components;
@tailwind utilities;
```
## open your forntend folder and paste the following code 
```json 

  "scripts": {
    "build": "tailwindcss -i ../static/src/input.css -o ../static/dist/output.css",
    "watch": "tailwindcss -i ../static/src/input.css -o ../static/dist/output.css --watch"
  }
}
```

add this part in your json , add comma in closing bracket before "scripts"

example 
```json 

{
  "dependencies": {
    "yarn": "^1.22.22"
  },
  "name": "GuidedProject",
  "version": "1.0.0",
  "main": "index.js",
  "repository": "git@github.com:kushalsubedi/guided-ecom.git",
  "author": "kushalsubedi <kushalsubedi55@gmail.com>",
  "license": "MIT",
  "devDependencies": {
    "autoprefixer": "^10.5.0",
    "postcss": "^8.5.10",
    "tailwindcss": "3"
  },
  "scripts": {
    "build": "tailwindcss -i ../static/src/input.css -o ../static/dist/output.css",
    "watch": "tailwindcss -i ../static/src/input.css -o ../static/dist/output.css --watch"
  }
}


```

you can paste this but remember commas


## Now lets build a view and create a route to check the project if it is working or not 

[!NOTE]
follow the `ecom_products` `views.py` and `urls.py`

[!WARNING]
Donot forget to check `config/urls.py` file and include app's `urls`

## after updating python code  and template code 
go to your forntend folder and run following command 
```bash
cd frontend # to jump into frontend folder 
yarn build # this will build tailwind css 
```
and now you can finally run your project with 
```bash 
uv run python manage.py runserver 
```
