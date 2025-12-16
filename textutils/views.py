# #  i have created this file - vivek
from django.http import HttpResponse
from django.shortcuts import render

# code for programming with mosh

# def index(request):
#     return HttpResponse('''<h1>Hello</h1> <a href="https://www.youtube.com/watch?v=rHux0gMZ3Eg&pp=ygUPZGphbmdvIHR1dG9yaWFs"> programming with mosh </a>''')

# def about(request):
#     return HttpResponse("Hello everyone")

def index(request):
    return render(request, 'index.html')


def analyze(request):
    texts = request.POST.get('text', 'default')
    removepunc = request.POST.get('removepunc', 'off')
    fullcaps = request.POST.get('fullcaps', 'off')
    newlineremover = request.POST.get('newlineremover', 'off')
    spaceremover = request.POST.get('spaceremover', 'off')
    charactercounter = request.POST.get('charactercounter', 'off')

    analyzed = texts
    purpose = []

    # Remove punctuation
    if removepunc == "on":
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        analyzed = "".join(char for char in analyzed if char not in punctuations)
        purpose.append("Removed Punctuation")

        params = {'purpose': 'remove punctuations', 'analyzed_text': analyzed}
        texts = analyzed

    # Convert to Uppercase
    if fullcaps == "on":
        analyzed = analyzed.upper()
        purpose.append("Converted to Uppercase")

        params = {'purpose': 'remove punctuations', 'analyzed_text': analyzed}
        texts = analyzed

    if newlineremover == "on":
     analyzed = analyzed.replace("\n", " ").replace("\r", "")
     purpose.append("Removed New Lines")

     params = {'purpose': 'remove punctuations', 'analyzed_text': analyzed}
     texts = analyzed


    # Remove extra spaces
    if spaceremover == "on":
        analyzed = " ".join(analyzed.split())
        purpose.append("Removed Extra Spaces")

        params = {'purpose': 'remove punctuations', 'analyzed_text': analyzed}
        texts = analyzed

    # Character counter
    if charactercounter == "on":
     count = len(analyzed.split())
     purpose.append("Word Count")
     analyzed = f"{analyzed}\n\nTotal Words: {count}"
     params = {'purpose': 'remove punctuations', 'analyzed_text': analyzed}

    if removepunc != "on" and fullcaps != "on" and newlineremover != "on" and spaceremover != "on" and charactercounter != "on":
       return HttpResponse("Error")

    return render(request, 'analyze.html', params)


# def index(request):
   
#     return render(request, 'index.html')
#     # return HttpResponse("Home")
# def ex1(request):
#     s = '''<h2> Navigation Bar <br> </h2>
#                 <a href="https://www.youtube.com/watch?v=5pUZwws812U&list=RD5pUZwws812U&start_radio=1">ABC</a><br>
#                 <a href="https://www.facebook.com/">Facebook</a><br>
#                 <a href="https://www.flipkard.com/">Flipkard</a><br>
#                 <a href="https://www.hindutantimes.com/">News</a><br>
#                 <a href="https://www.google.com/">Google</a>'''
#     return HttpResponse(s)

# def analyze(request):
#     # get the text
#     texts = request.GET.get('text', 'default')
#     removepunc = request.GET.get('removepunc', 'off')
#     fullcaps = request.GET.get('fullcaps', 'off')
#     newlineremover = request.GET.get('newlineremover', 'off')
#     spaceremover = request.GET.get('spaceremover', 'off')
#     charactercounter = request.GET.get('charactercounter', 'off')

#     if removepunc == "on":

#     # analyzed = texts
#        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
#        analyzed = ""
#        for char in texts:
#            if char not in punctuations:
#                analyzed = analyzed + char
            

#     if fullcaps == "on":
#         analyzed = ""
#         for char in texts:
#             analyzed = analyzed.upper()
                     

    #    params = {'purpose': 'remove punctuations', 'analyzed_text': analyzed}
    # # analyze the text
    #    return render(request, 'analyze.html', params)

    # elif fullcaps == "on":
    #     analyzed = ""
    #     for char in texts:
    #         analyzed = analyzed + char.upper()
        
    #     params = {'purpose': 'changed to uppercase', 'analyzed_text': analyzed}
    # # analyze the text
    #     return render(request, 'analyze.html', params)
    
    # elif  newlineremover == "on":
    #     analyzed = ""
    #     for char in texts:
    #         if char !="\n":
    #             analyzed = analyzed + char
        
    #     params = {'purpose': 'Removed NewLines', 'analyzed_text': analyzed}
    # # analyze the text
    #     return render(request, 'analyze.html', params)
    
    # elif spaceremover == "on":
    #     analyzed = ""
    #     for index, char in  enumerate(texts):
    #         if  not (texts[index] == " " and texts[index+1] == " "):
    #          analyzed = analyzed + char

    #     params = {'purpose': 'Removed NewLines', 'analyzed_text': analyzed}
    # # analyze the text
    #     return render(request, 'analyze.html', params)
    
    # elif charactercounter == "on":
    #     word = texts.split()
    #     count = len(word)
    #     # analyzed = ""
    #     # count = 0
    #     # for char in texts:
    #     #     count += 1

    #     # analyzed = count

    #     params = {'purpose': 'count characters', 'analyzed_text': count}
    # # analyze the text
    #     return render(request, 'analyze.html', params)


    # else:
        
    #     return HttpResponse("Error")



# def capfirst(request):
#     return HttpResponse("capitalize first <a href= '/'>back</a>")

# def newlineremove(request):
#     return HttpResponse("new line remove")

# def spaceremover(request):
#     return HttpResponse("space remover")

# def charcount(request):
#     return HttpResponse("character count")

