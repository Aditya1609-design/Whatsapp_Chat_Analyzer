import streamlit as st
import preprocessor , helper
from urlextract import URLExtract
extractor = URLExtract()
import matplotlib.pyplot as plt
import seaborn as sns 

st.sidebar.title("Whatsapp Chat Analyzer")

# to upload a file
uploaded_file = st.sidebar.file_uploader("Choose a File")
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocessor.preprocess(data) 
    
    # st.dataframe(df)
    
    # fetching unique users
    user_list =df['user'].unique().tolist()
    if 'group_notification' in user_list:
        user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0,"Overall")
    
    selecetd_user =st.sidebar.selectbox("Show Analysis wrt", user_list )
    
    if st.sidebar.button("Show Analysis"):
        
        # stats area
        num_messages , words  , num_media_messages , num_links_shared = helper.fetch_stats(selecetd_user , df)
        st.title("Top Statistics")
        col1 , col2 , col3 , col4 = st.columns(4)
        
        with col1:
            st.header("Total Messages")
            st.title(num_messages)
            
        with col2:
            st.header("Total words")
            st.title(words)
            
        with col3:
            st.header("Total media")
            st.title(num_media_messages)
            
        with col4:
            st.header("Total Links")
            st.title(num_links_shared)
            
        # monthly timeline
        st.title("Monthly timeline")
        monthly_timeline = helper.monthly_timeline(selecetd_user , df)
        fig , ax = plt.subplots()
        ax.plot(monthly_timeline['time'] , monthly_timeline['message'] , color="green")
        plt.xticks(rotation="vertical")
        st.pyplot(fig)
        
        # daily timeline
        st.title("Daily Timeline")
        daily_timeline = helper.daily_timeline(selecetd_user , df)
        fig , ax = plt.subplots()
        ax.plot(daily_timeline['only_date'] , daily_timeline['message'] , color="black")
        plt.xticks(rotation = "vertical")
        st.pyplot(fig)
        
        # weekly timeline
        st.title("Activity Map")
        col1 , col2 = st.columns(2)
        
        with col1:
            st.header("Most Busy day")
            busy_day = helper.week_activity_map(selecetd_user , df)
            fig , ax = plt.subplots()
            ax.bar(busy_day.index , busy_day.values)
            plt.xticks(rotation = "vertical")
            st.pyplot(fig)
            
        with col2:
            st.header("Most Busy Month")
            busy_month = helper.monlthy_activity_map(selecetd_user , df)
            fig , ax = plt.subplots()
            ax.bar(busy_month.index , busy_month.values , color="orange")
            plt.xticks(rotation = "vertical")
            st.pyplot(fig)
            
        
        st.title("User Activity")
        activity_helper = helper.activity_heatmap(selecetd_user , df)
        fig , ax = plt.subplots()
        ax =sns.heatmap(activity_helper) 
        st.pyplot(fig)
        
            
        # finding the busiest users in group
        
        if selecetd_user == 'Overall':
            st.title("Most Busy Users")
            x , y = helper.fetch_most_busy_users(df)
            fig , ax = plt.subplots()
            
            
            col1 , col2 = st.columns(2)
            
            with col1:
                ax.bar(x.index , x.values , color='red')
                plt.xticks(rotation='vertical')
                st.pyplot(fig)
                
            with col2:
                st.dataframe(y)
    

        # word cloud
        df_wc = helper.word_cloud(selecetd_user,df)
        st.title("Word cloud")
        fig , ax = plt.subplots()
        ax.imshow(df_wc)
        st.pyplot(fig)
        
        # most common words
        most_common_df = helper.most_common_words(selecetd_user , df)
        
        st.title("Most common words")
        
        fig,ax = plt.subplots()
        ax.barh(most_common_df[0] , most_common_df[1])
        plt.xticks(rotation='vertical')
        st.pyplot(fig)
        
        # emoji analysis
        emoji_df = helper.emoji_helper(selecetd_user , df)
        st.title("Emoji Analysis")
        
        col1 , col2 = st.columns(2)
        
        if emoji_df.empty:
            st.write("No emojis found for this user")
            
        else:
            with col1:
                st.dataframe(emoji_df)
            
            with col2:
                fig,ax = plt.subplots()
                ax.pie(emoji_df[1].head() , labels=emoji_df[0].head(), autopct='%0.2f')
                st.pyplot(fig)