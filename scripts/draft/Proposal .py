import pandas as pd
data_business = pd.read_json('E:\SQL\coursera_data_analysis_project\yelp_dataset\yelp_academic_dataset_business.json',lines=True, nrows=1)
data_checkin = pd.read_json('E:\SQL\coursera_data_analysis_project\yelp_dataset\yelp_academic_dataset_checkin.json',lines=True, nrows=1)
data_review = pd.read_json('E:\SQL\coursera_data_analysis_project\yelp_dataset\yelp_academic_dataset_review.json',lines=True, nrows=1)
data_tip = pd.read_json('E:\SQL\coursera_data_analysis_project\yelp_dataset\yelp_academic_dataset_tip.json',lines=True, nrows=1)
data_user = pd.read_json('E:\SQL\coursera_data_analysis_project\yelp_dataset\yelp_academic_dataset_user.json',lines=True, nrows=1)
data_photo = pd.read_json('E:\SQL\coursera_data_analysis_project\Yelp-Photos\Yelp Photos\yelp_photos\photos.json',lines=True, nrows=1)
print(data_business.columns, data_review.columns, data_checkin.columns, data_tip.columns, data_user.columns, data_photo.columns)

