use std::collections::VecDeque;
use pyo3::prelude::*;
use pyo3::exceptions::PyValueError;

/// Validated CSR traversal; unreachable vertices are -1.
pub fn bfs(offsets: &[usize], neighbors: &[usize], source: usize) -> Result<Vec<i64>, &'static str> {
    if offsets.len() < 2 { return Err("empty graph"); }
    let n=offsets.len()-1;
    if source>=n || offsets[0]!=0 || offsets[n]!=neighbors.len() ||
       offsets.windows(2).any(|w| w[0]>w[1]) || neighbors.iter().any(|&v| v>=n) {
        return Err("invalid CSR or source");
    }
    let mut d=vec![-1;n];
    let mut q=VecDeque::new();
    d[source]=0;
    q.push_back(source);
    while let Some(u)=q.pop_front() {
        for &v in &neighbors[offsets[u]..offsets[u+1]] {
            if d[v]<0 { d[v]=d[u]+1; q.push_back(v); }
        }
    }
    Ok(d)
}

#[pyfunction]
fn bfs_distances(py: Python<'_>, offsets: Vec<usize>, neighbors: Vec<usize>, source: usize) -> PyResult<Vec<i64>> {
    py.allow_threads(move || bfs(&offsets,&neighbors,source)).map_err(PyValueError::new_err)
}

#[pymodule]
fn _xvarna_graph_native(m: &Bound<'_,PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(bfs_distances,m)?)?;
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test] fn directed_and_isolated() {
        assert_eq!(bfs(&[0,2,3,3,3], &[1,2,2], 0).unwrap(), vec![0,1,1,-1]);
        assert_eq!(bfs(&[0,2,3,3,3], &[1,2,2], 2).unwrap(), vec![-1,-1,0,-1]);
    }
    #[test] fn malformed() {
        assert!(bfs(&[0,2], &[0],0).is_err());
        assert!(bfs(&[0,1], &[1],0).is_err());
    }
}
