import axios from "axios";

const Base_Url = "http://127.0.0.1:8000/employee/"


export async function getEmployeeDetails() {
    return await axios.get(Base_Url)
}

export async function addEmployee(data) {
    return await axios.post(Base_Url,data)
}

export async function getOneEmployee(id) {
    return await axios.get(Base_Url,`${id}/`)
}

export async function updateEmployee(id,data) {
    return await axios.put(Base_Url+`${id}/`,data)
}

export async function deleteEmployee(id) {
    return await axios.delete(Base_Url+`${id}/`)
    
}