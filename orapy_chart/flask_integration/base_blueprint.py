from flask import Blueprint, Flask

class BaseBlueprint(Blueprint):
    """Base blueprint class that all other blueprints inherit from"""
    
    sub_blueprint_classes = []

    def __init__(self, name: str, import_name: str, url_prefix: str = None,
        template_folder: str = 'templates', static_folder: str = 'static', 
        static_url_path: str = None):
        super().__init__(
            name, import_name, url_prefix=url_prefix,
            template_folder=template_folder,
            static_folder=static_folder,
            static_url_path=static_url_path
        )
        
        self.sub_blueprints = [cls() for cls in self.sub_blueprint_classes]
        self.register_middlewares()
        self.register_after_request()
        self.register_error_handlers()

    def register_after_request(self):
        """Override in child to register @after_request handlers"""
        pass

    def register_error_handlers(self):
        """Override in child to register @errorhandler handlers"""
        pass

    def register_middlewares(self):
        """Override in child to register @before_request handlers"""
        pass

    def register_sub_blueprints(self, app_or_bp):
        if isinstance(app_or_bp, Flask):
            app_or_bp.register_blueprint(self)
        for bp in self.sub_blueprints:
            if hasattr(bp, 'register_sub_blueprints'):
                bp.register_sub_blueprints(bp)
            app_or_bp.register_blueprint(bp)