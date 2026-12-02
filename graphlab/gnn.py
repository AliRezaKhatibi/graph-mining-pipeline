"""Small educational dense GCN in PyTorch; not a scalable sparse trainer."""
import torch
from torch import nn

def normalize_adjacency(a):
    if a.ndim!=2 or a.shape[0]!=a.shape[1]:raise ValueError("Square adjacency required")
    if not torch.is_floating_point(a) or not torch.isfinite(a).all() or (a<0).any():
        raise ValueError("Finite nonnegative floating-point adjacency required")
    if not torch.allclose(a,a.T):raise ValueError("Symmetric adjacency required")
    a=a+torch.eye(a.shape[0],device=a.device,dtype=a.dtype)
    d=a.sum(dim=1).rsqrt()
    return d[:,None]*a*d[None,:]

class GCN(nn.Module):
    def __init__(self,in_features,hidden,out_features):
        super().__init__()
        self.first=nn.Linear(in_features,hidden,bias=False)
        self.second=nn.Linear(hidden,out_features,bias=False)
    def forward(self,x,a_norm):
        return a_norm@self.second(torch.relu(a_norm@self.first(x)))
