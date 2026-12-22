"""Repository connection registry with explicit, least-privilege permissions."""
ALLOWED={"read","write_branch","open_pr","comment"}
FORBIDDEN={"admin","force_push","delete_branch","direct_merge_main"}
class RegistryError(ValueError): pass
class RepositoryRegistry:
    def __init__(self): self._repos={}
    def connect(self,name,permissions,environment="dev"):
        if not str(name).strip(): raise RegistryError("repository name is required")
        if name in self._repos: raise RegistryError(f"already connected: {name}")
        perms=set(permissions or [])
        if not perms: raise RegistryError("explicit permissions are required")
        bad=perms & FORBIDDEN
        if bad: raise RegistryError(f"forbidden permissions: {sorted(bad)}")
        unknown=perms-ALLOWED
        if unknown: raise RegistryError(f"unknown permissions: {sorted(unknown)}")
        if "write_branch" in perms and "read" not in perms:
            raise RegistryError("write_branch requires read")
        if environment=="prod" and "write_branch" in perms:
            raise RegistryError("prod connections are read/comment only in this lab")
        self._repos[name]={"name":name,"permissions":sorted(perms),"environment":environment}
        return dict(self._repos[name])
    def can(self,name,action):
        repo=self._repos.get(name); return bool(repo) and action in repo["permissions"]
    def require(self,name,action):
        if name not in self._repos: raise RegistryError(f"not connected: {name}")
        if not self.can(name,action): raise RegistryError(f"{name} may not {action}")
        return True
    def disconnect(self,name):
        if name not in self._repos: raise RegistryError(f"not connected: {name}")
        del self._repos[name]; return True
    def list(self): return [dict(self._repos[k]) for k in sorted(self._repos)]
