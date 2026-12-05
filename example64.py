subject_list = ["c language", "c++", "java", "python"]

# with using map and lambda function :

result = list(map(lambda subject : len(subject),subject_list))
print(result)

result = list(map(lambda subject : (subject, len(subject)), subject_list))
print(result)