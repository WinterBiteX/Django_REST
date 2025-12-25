import React, { useEffect, useState } from 'react'
import { Container, Row } from 'react-bootstrap';
import Table from 'react-bootstrap/Table';
import { getEmployeeDetails } from '../services/api';

function Detail() {

    const [employees,setEmployees] = useState()

    async function displayEmployee() {
        let result = await getEmployeeDetails()

        if (result.status > 199 && result.status < 300)
        {
            setEmployees(result.data)
        }
            
        console.log(result)
    }
    useEffect(()=>{
        displayEmployee()
    })
  return (
    <div>
        <Container className="d-flex justify-content-center align-items-center min-vh-50">
            
            <Row>
                <div>
                    <h1 style={styles.heading}>Employee Table</h1>
                </div>
                <Table striped bordered hover>
                    <thead>
                        <tr>
                        <th>ID</th>
                        <th>Employee Name</th>
                        <th>Place</th>
                        <th>Company</th>
                        <th>Age</th>
                        <th>Salary</th>
                        <th>Mobile</th>
                        <th>Action</th>
                        </tr>
                    </thead>
                    <tbody>
                        {
                            employees && employees.map((i)=>(
                                <tr>
                                    <td>{i.id}</td>
                                    <td>{i.Name}</td>
                                    <td>{i.Place}</td>
                                    <td>{i.Company}</td>
                                    <td>{i.Age}</td>
                                    <td>{i.Salary}</td>
                                    <td>{i.Mobile}</td>
                                    <td>
                                        <a href="" className='btn btn-outline-success me-3'>Edit</a>
                                        <a href="" className='btn btn-outline-danger'>Delete</a>
                                    </td>
                                </tr>
                            ))
                        }
                    </tbody>
                </Table>
            </Row>
        </Container>
      
    </div>
  )
}

const styles = {
    heading:{
        color:'red',                // styling 
        textAlign:'center',
        paddingBottom:'30px',
    }
}

export default Detail
