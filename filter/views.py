from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def about_me(request):
    return render(request, 'about.html')

def contact(request):
    return render(request,'contact.html')   

def analyze(request):
    djtext = request.POST.get('text', 'default')
    #Check checkbox value
    removepunc = request.POST.get('removepunc', 'off')
    fullcaps= request.POST.get('fullcaps','off')
    newlineremover=request.POST.get('newlineremover','off')
    extraspaceremover=request.POST.get('extraspaceremover','off')
    count=request.POST.get('count','off')
    
#Check which checkbox is on
   
    if(removepunc=='on'):
        punctuations = '''.,;:?!'"-_()[]{}.../\\@&*#%^$'''
        analyzed = ""
        for char in djtext:
            if char not in punctuations:
                 analyzed = analyzed + char
        lists = {'purpose': 'Remove Punctuation', 'analyzed_text': analyzed}
        djtext = analyzed
    
    if(fullcaps=='on'):
        analyzed=""
        for char in djtext:
            analyzed= analyzed + char.upper()
            
        lists = {'purpose': 'Changed to UpperCase', 'analyzed_text': analyzed}
        djtext = analyzed

    if(newlineremover=='on'):
        analyzed=""
        for char in djtext:
            if char !="\n" and char!="\r":
                analyzed= analyzed + char
                
        lists = {'purpose': 'Remove New Line', 'analyzed_text': analyzed}
        djtext = analyzed
        
    if(extraspaceremover=='on'):
        analyzed=""
        for index,char in enumerate(djtext):
            if not (djtext[index] == " " and index + 1 < len(djtext) and djtext[index + 1] == " "):
                analyzed = analyzed + char
        lists = {'purpose': 'Remove extra space', 'analyzed_text': analyzed}
        djtext = analyzed

    if(count=='on'):
        analyzed=len(djtext)
        lists = {'purpose': 'Count Characters', 'analyzed_text': analyzed}
        djtext = analyzed
        
    if(removepunc!='on' and fullcaps!='on' and newlineremover!='on' and extraspaceremover!='on' and count!='on'):
        return HttpResponse("Error, please select any operation and try again!!!.")

    return render(request, 'analyze.html', lists)