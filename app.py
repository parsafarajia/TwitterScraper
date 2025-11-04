import tweepy
from tweepy import OAuthHandler
 
consumer_key = 'afNZ9clYi106YGrDDGjcgbtiC'
consumer_secret = 'LJsub99G6z1fehKoIEXkYYr9BLE3QI27OgKjzIwiMKBf6zQtwa'
access_token = '1985554423448551426-0iH0c31E82PVm1LalFdfecKZn05K4W'
access_secret = 'DAllYZurvdKshVktSaVpWf7hXhknhhzFRwkgUGiJtfSN4'
 
auth = OAuthHandler(consumer_key, consumer_secret)
auth.set_access_token(access_token, access_secret)
 
api = tweepy.API(auth)

client = tweepy.Client(
    consumer_key=consumer_key,
    consumer_secret=consumer_secret,
    access_token=access_token,
    access_token_secret=access_secret
)