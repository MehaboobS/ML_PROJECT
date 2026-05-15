class RFESelectorTransformer():
    def __init__(self, selected_features_names, all_transformed_feature_names):
        self.selected_features_names = selected_features_names
        self.all_transformed_feature_names = all_transformed_feature_names
        self.feature_indices_ = None

    def fit(self, X, y=None):
        self.feature_indices_ = [
            self.all_transformed_feature_names.get_loc(col)
            for col in self.selected_features_names
            if col in self.all_transformed_feature_names
        ]
        return self

    def transform(self, X):
        if self.feature_indices_ is None:
            raise RuntimeError("Transformer not fitted yet")
        return X[:, self.feature_indices_]