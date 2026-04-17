#install.packages(c("tidyverse", "caret", "class"))
library(tidyverse)
library(caret)
library(class)

# Load dataset
titanic <- read_csv("titanic.csv")

# Data cleanup
titanic_clean <- titanic %>%
  select(Survived, Pclass, Sex, Age, SibSp, Parch, Fare, Embarked) %>%
  mutate(
    Age = ifelse(is.na(Age), median(Age, na.rm = TRUE), Age),
    Embarked = ifelse(is.na(Embarked), "S", Embarked)
  )
titanic_clean$Sex <- as.numeric(titanic_clean$Sex == "male")
titanic_clean$Embarked <- as.numeric(factor(titanic_clean$Embarked, levels = c("C", "Q", "S")))

set.seed(42)
index <- createDataPartition(titanic_clean$Survived, p = 0.8, list = FALSE)
train <- titanic_clean[index, ]
test <- titanic_clean[-index, ]
nrow(titanic_clean)  
nrow(train)          
nrow(test)           

train_x <- train %>% select(-Survived)
train_y <- train$Survived
test_x <- test %>% select(-Survived)
test_y <- test$Survived

preProc <- preProcess(train_x, method = c("center", "scale"))

train_x <- predict(preProc, train_x)
test_x <- predict(preProc, test_x)

# Check for zero variances 
sum(is.na(train_x))
sum(is.na(test_x))
#======IF the above two lines result is NOT zero then this part is valid=====
# Resolve for those variances by introducing dummy variables
# Also called one-hot encoding
for(col in names(train_x)) {
  if(any(is.na(train_x[[col]]))) {
    med_val <- median(train_x[[col]], na.rm = TRUE)
    train_x[[col]][is.na(train_x[[col]])] <- med_val
  }
}

for(col in names(test_x)) {
  if(any(is.na(test_x[[col]]))) {
    med_val <- median(test_x[[col]], na.rm = TRUE)
    test_x[[col]][is.na(test_x[[col]])] <- med_val
  }
}
# Impute numeric columns in test_x using median from train_x
for(col in names(test_x)) {
  if(is.numeric(test_x[[col]])) {
    if(any(is.na(test_x[[col]]))) {
      med_val <- median(train_x[[col]], na.rm = TRUE)  # use median from train_x
      test_x[[col]][is.na(test_x[[col]])] <- med_val
    }
  }
}
#============End of optional one-hot encoding and/or impute============
k <- 5
pred_knn <- knn(train = train_x, test = test_x, cl = train_y, k = k)
confusionMatrix(factor(pred_knn), factor(test_y))
