import pandas as pd
from urlextract import URLExtract
extractor = URLExtract()
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from collections import Counter
import emoji

def fetch_stats(selected_user , df):
    
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
        
    # fetch the number of messages
    num_messages = df.shape[0]
    
    # fetch the total number of words
    words = []
    for message in df['message']:
        if pd.notnull(message):
            words.extend(message.split())
            
    # fetch the number of media messages
    num_media_messages = df[df['message'] == ' <Media omitted>'].shape[0]
    
    # fetch the number of media shared
    links = []
    
    for message in df['message']:
        if pd.notnull(message):
            links.extend(extractor.find_urls(message))
            
    return num_messages , len(words) , num_media_messages , len(links)


def fetch_most_busy_users(df):
    x = df['user'].value_counts().head()
    y =round ((df['user'].value_counts()/df.shape[0])*100 , 2).reset_index()
    y.columns = ['name' , 'precentage']
    
    return x , y
    
    
def word_cloud(selected_user , df):
    
    if selected_user != 'Overall':
        df = df[df['user']== selected_user]
        
    wc = WordCloud(width=500,height=500,min_font_size=10,background_color='white')
    df_wc = wc.generate(df['message'].str.cat(sep=" "))
    
    return df_wc

def most_common_words(selected_user , df):
    
    f = open('stop_hinglish.txt' , 'r')
    stop_words = f.read()
    
    if selected_user != 'Overall':
        df = df[df['user']== selected_user]
        
    temp = df[df['user'] != 'group_notification']
    temp = temp[temp['message'] != '<Media omitted>']
    
    words = []
    for message in temp['message']:
        for word in message.lower().split():
            if word not in stop_words:
                words.append(word)
                
    most_common_df = pd.DataFrame(Counter(words).most_common(20))
    
    return most_common_df
        
def emoji_helper(selected_user , df):
    if selected_user != 'Overall':
        df = df[df['user']== selected_user]
        
    emojis= []
    for message in df['message']:
        # here i am not using the older version of emoji (in older verison of it they uses emoji.UNICODE_EMOJI)
        emojis.extend([c for c in message if c in emoji.EMOJI_DATA])
        
    emoji_df = pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))))
    
    
    return emoji_df


def monthly_timeline(selected_user , df):
    if selected_user != 'Overall':
        df = df[df['user']== selected_user]
       
    timeline = df.groupby(['year' , 'month_num' , 'month']).count()['message'].reset_index()
    
    
    time = []
    for i in range(timeline.shape[0]):
        time.append(timeline['month'][i] + "-" + str(timeline['year'][i]))
        
    timeline['time'] = time
        
    return timeline


def daily_timeline(selected_user , df):
    if selected_user != 'Overall':
        df = df[df['user']== selected_user] 
        
    daily_timeline =df.groupby('only_date').count()['message'].reset_index()
    
    
    return daily_timeline

def week_activity_map(selected_user , df):
    if selected_user != 'Overall':
        df = df[df['user']== selected_user] 
    
    weely_df = df['day_name'].value_counts()
    
    
    return weely_df


def monlthy_activity_map(selected_user , df):
    
    if selected_user != 'Overall':
        df = df[df['user']== selected_user]
        
    monthly_df = df['month'].value_counts()
    
    return monthly_df



def activity_heatmap(selected_user , df):
    
    if selected_user != 'Overall':
        df = df[df['user']== selected_user]
        
    activity_helper = df.pivot_table(index="day_name" , columns="period" , values="message" , aggfunc="count").fillna(0)
    
    return activity_helper
        