import React, { useState } from 'react'
import InputField from './pages/InputField'
import Detail from './pages/Detail'

function App() {
  const [refreshRequired,setRefreshRequired] = useState('')
  const [empId,setEmpId] = useState()
  return (
    <>
      <InputField setRefreshRequired = {setRefreshRequired}/>
      <Detail refreshRequired = {refreshRequired}/>
    </>
  )
}

export default App
