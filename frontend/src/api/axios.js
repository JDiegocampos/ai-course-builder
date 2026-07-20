import axios from "axios";

const api = axios.create({
    baseURL: "http://127.0.0.1:8000/api",
    headers: {
        "Content-Type": "application/json",
    },
});

export default api;

api.interceptors.response.use(

    response=>response,

    error=>{

        console.error(error);

        return Promise.reject(error);

    }

);