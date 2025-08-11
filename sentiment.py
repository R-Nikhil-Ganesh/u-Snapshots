from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

def sentiment_analyzer(data):
    tit_sc=[]
    com_sc=[]
    sia=SentimentIntensityAnalyzer()
    for i in data:
        avg_pos_c=avg_neg_c=avg_neu_c=avg_comp_c=0
        vs_t = sia.polarity_scores(i["title"])
        #print("title:",i["title"],end='')
        tit_sc.append((i["title"],vs_t["compound"]))
        #print(vs_t)
        #print("\n")
        if not i["comments"]:
            #print(f"Post '{i['title']}' has no comments, skipping.")
            continue
        else:
            l=[vs_t["compound"],vs_t["pos"],vs_t["neg"],vs_t["neu"]]
            for j in i["comments"]:
                vs_c= sia.polarity_scores(j)
                #print("\n",j)
                #print(vs_c)
                avg_pos_c += vs_c["pos"]
                avg_neg_c += vs_c["neg"]
                avg_neu_c += vs_c["neu"]
                avg_comp_c += vs_c["compound"]
            avg_pos_c /= len(i["comments"])
            avg_neg_c /= len(i["comments"])
            avg_neu_c /= len(i["comments"])
            avg_comp_c /= len(i["comments"])
            com_sc.append(avg_comp_c)

    avg_tit_s=0
    for i in range(0,len(tit_sc)):
        avg_tit_s+=tit_sc[i][1]
    avg_tit_s /= len(tit_sc)

    avg_com_s=0
    for i in range(0,len(com_sc)):
        avg_com_s+=com_sc[i]
    avg_com_s /= len(com_sc)

    most_pos_title = max(tit_sc, key=lambda x: x[1])
    most_neg_title = min(tit_sc, key=lambda x: x[1])

    var_tit_s=0
    var_com_s=0

    for i in range(0,len(tit_sc)):
        var_tit_s+=(tit_sc[i][1]-avg_tit_s)**2
    var_tit_s /= len(tit_sc)

    for i in range(0,len(com_sc)):
        var_com_s+=(com_sc[i]-avg_com_s)**2
    var_com_s /= len(com_sc)

    return{
        "average_title_sentiment": avg_tit_s,
        "average_comment_sentiment": avg_com_s,
        "variance_title_sentiment": var_tit_s,
        "variance_comment_sentiment": var_com_s,
        "most_positive_title": {
        "title": most_pos_title[0],
        "score": most_pos_title[1]
        },
        "most_negative_title": {
        "title": most_neg_title[0],
        "score": most_neg_title[1]
        },
        "titles": tit_sc,
        "comment_averages": com_sc
    }