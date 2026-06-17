import re
import pandas as pd

def preprocess(data):

    # Pattern for Android WhatsApp exports
    pattern = r'(\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}\s?[apAP][mM]\s-\s)'

    # Split messages and dates
    messages = re.split(pattern, data)[1:]

    dates = messages[::2]
    msgs = messages[1::2]

    df = pd.DataFrame({
        'message_date': dates,
        'user_message': msgs
    })

    # Remove trailing " - "
    df['message_date'] = df['message_date'].str.replace(' - ', '', regex=False)

    # Convert date column
    df['message_date'] = pd.to_datetime(
        df['message_date'],
        format='%d/%m/%y, %I:%M %p',
        # invalid dates becomes Nat instead of crashing the program
        errors='coerce'
    )

    df.rename(columns={'message_date': 'date'}, inplace=True)

    users = []
    messages = []

    for msg in df['user_message']:

        entry = re.split(r'([^:]+):\s', msg, maxsplit=1)

        if len(entry) >= 3:
            users.append(entry[1].strip())
            messages.append(entry[2].strip())
        else:
            users.append('group_notification')
            messages.append(msg.strip())

    df['user'] = users
    df['message'] = messages

    df.drop(columns=['user_message'], inplace=True)

    # Date features
    df['year'] = df['date'].dt.year
    df['month_num'] = df['date'].dt.month
    df['month'] = df['date'].dt.month_name()
    df['day'] = df['date'].dt.day
    df['day_name'] = df['date'].dt.day_name()
    df['hour'] = df['date'].dt.hour
    df['minute'] = df['date'].dt.minute
    df['only_date'] = df['date'].dt.date

    # Hour period
    period = []

    for hour in df['hour']:
        if hour == 23:
            period.append('23-00')
        elif hour == 0:
            period.append('00-01')
        else:
            period.append(f'{hour}-{hour+1}')

    df['period'] = period

    return df