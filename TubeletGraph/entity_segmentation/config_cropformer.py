"""
Configuration file for CropFormer Entity Segmentation
All parameters previously defined through argparse are now centralized here.
"""

class CropFormerConfig:
    """Configuration class for CropFormer entity segmentation"""
    
    # Path to main config file
    config = "configs/default.yaml"
    
    # Dataset configuration
    dataset = 'vost'  # Dataset to run
    split = 'val'     # Split to process (e.g., 'train', 'val')
    
    # Worker configuration
    num_workers = 1   # Number of workers for parallel processing
    wid = 0          # Worker ID for distributed processing
    
    @classmethod
    def get_config(cls):
        """
        Returns a dictionary of all configuration parameters
        """
        return {
            'config': cls.config,
            'dataset': cls.dataset,
            'split': cls.split,
            'num_workers': cls.num_workers,
            'wid': cls.wid
        }
    
    @classmethod
    def update_config(cls, **kwargs):
        """
        Update configuration parameters
        
        Args:
            **kwargs: Key-value pairs to update configuration
        """
        for key, value in kwargs.items():
            if hasattr(cls, key):
                setattr(cls, key, value)
            else:
                raise ValueError(f"Unknown configuration parameter: {key}")
    
    @classmethod
    def display_config(cls):
        """Print current configuration"""
        print("CropFormer Configuration:")
        print(f"  Config file: {cls.config}")
        print(f"  Dataset: {cls.dataset}")
        print(f"  Split: {cls.split}")
        print(f"  Number of workers: {cls.num_workers}")
        print(f"  Worker ID: {cls.wid}")
