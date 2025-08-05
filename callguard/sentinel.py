class Sentinel:
    """
    A singleton-like class for creating named, immutable sentinel values.

    Sentinels are unique, hashable objects often used to represent special
    values such as "unset", "missing", or "default". Each unique name
    corresponds to a single shared instance (multiton pattern).

    Attributes:
        _name (str): The name of the sentinel (e.g., "MISSING").
        _truthy (bool): Controls the truthiness of the sentinel when evaluated
            in a boolean context.
        _frozen (bool): Internal flag to prevent attribute mutation after initialization.

    Parameters:
        name (str): A unique identifier for the sentinel.
        truthy (bool): Optional boolean value that determines how the sentinel
            behaves in a boolean context (default is False).

    Example:
        >>> a = Sentinel("FOO")
        >>> b = Sentinel("FOO")
        >>> a is b
        True

        >>> bool(Sentinel("TRUTHY", truthy=True))
        True
    """

    _instances = {}

    def __new__(cls, name: str, truthy=False):
        """
        Creates or retrieves a singleton instance of a Sentinel with the given name.

        Ensures that only one instance per name exists across the application.

        Args:
            name (str): The unique name for the sentinel instance.
            truthy (bool): Whether the sentinel should evaluate to True or False
                        in a boolean context.

        Returns:
            Sentinel: The unique instance corresponding to the given name.
        """
        if name not in cls._instances:
            instance = super().__new__(cls)
            instance._frozen = False
            instance._name = str(name)
            instance._truthy = bool(truthy)
            instance._frozen = True
            cls._instances[name] = instance
        return cls._instances[name]

    def __repr__(self):
        """
        Returns the name of the sentinel.

        Returns:
            str: A string like "MISSING".
        """
        return str(self._name)  # type: ignore

    def __call__(self, *args, **kwargs):
        """
        Makes the sentinel callable and always returns itself.

        This allows sentinels to be used in callable contexts without error.

        Returns:
            Sentinel: The sentinel itself.
        """
        return self

    def __bool__(self):
        """
        Returns the configured truthiness of the sentinel.

        Returns:
            bool: The truthy value set during initialization.
        """
        return self._truthy  # type: ignore

    def __setattr__(self, name, value):
        """
        Prevents mutation of sentinel attributes after initialization.

        Raises:
            AttributeError: If any attribute other than '_frozen' is modified
                            after the object is frozen.
        """
        if getattr(self, "_frozen", False) and name != "_frozen":
            message = f'Can\'t modify attribute "{name}" after initialization'
            raise AttributeError(message)
        super().__setattr__(name, value)


MISSING = Sentinel("MISSING")
"""
A globally shared sentinel used to indicate a missing or unset value.

Useful as a default parameter value or a placeholder where `None` is a valid value.
Always evaluates as False in boolean context.
"""
