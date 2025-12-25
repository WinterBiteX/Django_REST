import React, { useState } from 'react'
import { Form, Button, Container, Row, Col, Card } from "react-bootstrap";
import { addEmployee } from '../services/api';

function InputField({setRefreshRequired}) {
    const [employee,setEmployee] = useState({
        Name:"",
        Place:"",
        Company:"",
        Age:"",
        Salary:"",
        Mobile:""
    })
    async function saveEmployee() {
        let result = await addEmployee(employee)
        console.log(result)
        setRefreshRequired("Reload")
    }
  return (
    <div>
        <Container className="d-flex justify-content-center align-items-center min-vh-100">
        <Row className="w-100">
            <Col xs={12} md={6} lg={4} className="mx-auto">
                <Card className="p-4 shadow">
                    <h2 className="text-center mb-4">Employee Form</h2>
                    <Form onSubmit={saveEmployee}>
                        {/* Name */}
                        <Form.Group className="mb-3" controlId="formName">
                            <Form.Label>Name</Form.Label>
                            <Form.Control type="text" placeholder="Enter name" onChange={(e)=>setEmployee({...employee,Name:e.target.value})} />
                        </Form.Group>

                        {/* Place */}
                        <Form.Group className="mb-3" controlId="formPlace">
                            <Form.Label>Place</Form.Label>
                            <Form.Control type="text" placeholder="Enter place" onChange={(e)=>setEmployee({...employee,Place:e.target.value})}/>
                        </Form.Group>

                        {/* Company */}
                        <Form.Group className="mb-3" controlId="formCompany">
                            <Form.Label>Company</Form.Label>
                            <Form.Control type="text" placeholder="Enter company" onChange={(e)=>setEmployee({...employee,Company:e.target.value})}/>
                        </Form.Group>

                        {/* Age */}
                        <Form.Group className="mb-3" controlId="formAge">
                            <Form.Label>Age</Form.Label>
                            <Form.Control type="number" placeholder="Enter age" onChange={(e)=>setEmployee({...employee,Age:e.target.value})}/>
                        </Form.Group>

                        {/* Salary */}
                        <Form.Group className="mb-3" controlId="formSalary">
                            <Form.Label>Salary</Form.Label>
                            <Form.Control type="number" placeholder="Enter salary" onChange={(e)=>setEmployee({...employee,Salary:e.target.value})}/>
                        </Form.Group>

                        {/* Mobile */}
                        <Form.Group className="mb-3" controlId="formMobile">
                            <Form.Label>Mobile</Form.Label>
                            <Form.Control type="tel" placeholder="Enter mobile number" onChange={(e)=>setEmployee({...employee,Mobile:e.target.value})}/>
                        </Form.Group>

                        {/* Submit Button */}
                        <Button variant="primary" type="submit" className="w-100">
                            Submit
                        </Button>
                    </Form>
                </Card>
            </Col>
        </Row>
    </Container>
        
    </div>
  )
}

export default InputField
